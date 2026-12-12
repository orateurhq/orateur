"""Audio capture for speech recognition."""

import logging
import math
import sys
import threading
import time
from typing import Optional

import numpy as np
import sounddevice as sd

log = logging.getLogger(__name__)

# PortAudio's stop() waits for the buffer to drain. On PipeWire that call often
# never returns, so the bar stays on "Recording..." and the next open records
# silence. abort() drops the buffer. A fixed blocksize (1024) at 16 kHz also
# makes the PipeWire ALSA plugin deliver a short burst of zeros and then stop
# calling us; blocksize 0 lets the device choose its period.
_STOP_JOIN_TIMEOUT_S = 0.75
_START_JOIN_TIMEOUT_S = 5.0
_WHISPER_RATE = 16000
# Linux Bluetooth headsets are 48 kHz. Asking PortAudio for 16 kHz there comes
# back near silence. Capture natively and resample. Other platforms already
# record speech correctly at 16 kHz.
_CAPTURE_RATE = 48000 if sys.platform == "linux" else _WHISPER_RATE


class AudioCapture:
    """Handles audio recording for STT."""

    def __init__(self, device_id: Optional[int] = None, config=None):
        self.sample_rate = _WHISPER_RATE
        self.channels = 1
        self.dtype = np.float32

        self.preferred_device_id = device_id or (config.get_setting("audio_device_id") if config else None)
        self.config = config

        self.is_recording = False
        self.audio_data = []
        self.lock = threading.Lock()
        self.stream = None
        self.record_thread = None
        self._level_callback = None
        self._stop_event = threading.Event()
        self._stream_ready = threading.Event()
        self._stream_error: Optional[BaseException] = None
        self._opened_rate = _CAPTURE_RATE
        self._last_level = 0.0
        # None: PortAudio's default input. The first enumerated device is often
        # a PipeWire node that is not the default source and captures silence.
        self._input_device: Optional[int] = None

        self._init_device()

    def _init_device(self) -> None:
        if self.preferred_device_id is None:
            return
        try:
            info = sd.query_devices(device=self.preferred_device_id, kind="input")
            if info["max_input_channels"] > 0:
                self._input_device = int(self.preferred_device_id)
                return
        except Exception:
            pass
        log.warning(
            "audio_device_id %s is not an input device; using the system default",
            self.preferred_device_id,
        )
        self.preferred_device_id = None
        self._input_device = None

    def start_recording(self, level_callback=None) -> bool:
        """Start recording. level_callback(chunk_rms: float) is called per chunk if provided."""
        if self.is_recording:
            return True
        if not self._wait_for_capture_thread(_START_JOIN_TIMEOUT_S):
            log.error("Previous capture stream is still closing; not opening another")
            return False
        try:
            self._stop_event.clear()
            self._stream_ready.clear()
            self._stream_error = None
            self._last_level = 0.0
            with self.lock:
                self.audio_data = []
                self._level_callback = level_callback
                self.is_recording = False
            self.record_thread = threading.Thread(target=self._record_audio, name="orateur-audio-capture", daemon=True)
            self.record_thread.start()
            if not self._stream_ready.wait(timeout=_START_JOIN_TIMEOUT_S):
                log.error("Timed out opening the input stream")
                self._stop_event.set()
                return False
            if self._stream_error is not None:
                log.error("Record error: %s", self._stream_error)
                return False
            with self.lock:
                self.audio_data = []
                self.is_recording = True
            return True
        except Exception as e:
            log.error("Failed to start: %s", e)
            with self.lock:
                self.is_recording = False
            return False

    def stop_recording(self) -> Optional[np.ndarray]:
        with self.lock:
            if not self.is_recording:
                return None
            self.is_recording = False
            self._level_callback = None
            chunks = self.audio_data
            self.audio_data = []
        self._stop_event.set()
        # Do not wait out a stuck PortAudio stop(). The next start joins the rest.
        self._wait_for_capture_thread(_STOP_JOIN_TIMEOUT_S)
        audio = _finalize_audio(chunks)
        if audio is None:
            return None
        return _to_whisper_rate(audio, self._opened_rate, _WHISPER_RATE)

    def _wait_for_capture_thread(self, timeout: float) -> bool:
        thread = self.record_thread
        if thread is None or not thread.is_alive():
            return True
        thread.join(timeout=timeout)
        alive = thread.is_alive()
        if alive:
            log.warning("Capture thread still running after %.2fs", timeout)
        return not alive

    def _callback(self, indata, frames, time_info, status) -> None:
        if status:
            log.warning("Audio status: %s", status)
        cb = None
        chunk = None
        with self.lock:
            if not self.is_recording:
                return
            chunk = np.array(indata[:, 0], dtype=np.float32, copy=True)
            self.audio_data.append(chunk)
            now = time.monotonic()
            if self._level_callback is not None and now - self._last_level >= 0.05:
                self._last_level = now
                cb = self._level_callback
        if cb is not None and chunk is not None and chunk.size:
            rms = float(np.sqrt(np.mean(chunk**2)))
            try:
                cb(rms)
            except Exception as e:
                log.debug("level_callback error: %s", e)

    def _open_stream(self) -> sd.InputStream:
        rates = [_CAPTURE_RATE]
        if _WHISPER_RATE not in rates:
            rates.append(_WHISPER_RATE)
        last_error: Optional[BaseException] = None
        for rate in rates:
            kwargs = dict(
                samplerate=rate,
                channels=self.channels,
                dtype=self.dtype,
                blocksize=0,
                callback=self._callback,
            )
            if self._input_device is not None:
                kwargs["device"] = self._input_device
            try:
                stream = sd.InputStream(**kwargs)
                stream.start()
            except Exception as e:
                last_error = e
                log.warning("Could not open input at %s Hz: %s", rate, e)
                continue
            self._opened_rate = rate
            try:
                dev = stream.device[0] if isinstance(stream.device, (tuple, list)) else stream.device
                name = sd.query_devices(dev)["name"]
            except Exception:
                dev, name = self._input_device, "?"
            log.info("Input stream open (device %s: %s, %s Hz)", dev, name, rate)
            return stream
        assert last_error is not None
        raise last_error

    def _record_audio(self) -> None:
        stream = None
        try:
            stream = self._open_stream()
            self.stream = stream
            self._stream_ready.set()
            while not self._stop_event.wait(0.05):
                pass
        except Exception as e:
            self._stream_error = e
            log.error("Record error: %s", e)
            with self.lock:
                self.is_recording = False
            self._stream_ready.set()
        finally:
            self.stream = None
            _close_stream(stream)

    @staticmethod
    def get_available_devices() -> list[dict]:
        try:
            devs = sd.query_devices()
            result = []
            for i, d in enumerate(devs):
                if d["max_input_channels"] > 0:
                    result.append({"id": i, "name": d["name"]})
            return result
        except Exception:
            return []


def _close_stream(stream) -> None:
    """Drop the input stream without waiting for PortAudio to drain it."""
    if stream is None:
        return
    try:
        if not stream.closed and stream.active:
            stream.abort()
    except Exception:
        log.debug("Input stream abort failed", exc_info=True)
    try:
        if not stream.closed:
            stream.close()
    except Exception:
        log.debug("Input stream close failed", exc_info=True)


def _finalize_audio(chunks: list) -> Optional[np.ndarray]:
    if not chunks:
        return None
    try:
        audio = np.concatenate(chunks, axis=0)
        if audio.ndim > 1:
            audio = audio.flatten()
        if audio.dtype != np.float32:
            audio = audio.astype(np.float32)
        if not audio.flags["C_CONTIGUOUS"]:
            audio = np.ascontiguousarray(audio, dtype=np.float32)
    except Exception as e:
        log.error("Failed to process: %s", e)
        return None
    return audio


def _to_whisper_rate(audio: np.ndarray, source_rate: int, target_rate: int) -> np.ndarray:
    if source_rate == target_rate or audio.size == 0:
        peak = float(np.max(np.abs(audio))) if audio.size else 0.0
        log.info("Captured %.2fs audio (peak %.4g)", audio.size / target_rate, peak)
        return audio
    from scipy.signal import resample_poly

    divisor = math.gcd(int(source_rate), int(target_rate))
    converted = resample_poly(audio, target_rate // divisor, source_rate // divisor)
    converted = np.ascontiguousarray(converted, dtype=np.float32)
    peak = float(np.max(np.abs(converted))) if converted.size else 0.0
    log.info(
        "Captured %.2fs audio at %s Hz, resampled to %s Hz (peak %.4g)",
        converted.size / target_rate,
        source_rate,
        target_rate,
        peak,
    )
    return converted
