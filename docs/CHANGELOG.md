# CHANGELOG


## v0.5.4 (2026-12-12)
### Bug fixes

* fix(launcher): prefer the installed runtime venv over the project .venv ([`856ba27`](https://github.com/orateurhq/orateur/commit/856ba27547e1d26803201bd58118e0255c16d519))
* fix(audio): stop recording reliably on PipeWire and capture Bluetooth headsets ([`6eca72c`](https://github.com/orateurhq/orateur/commit/6eca72c08fff42f1e9864215b3ce8b7e4fe788d6))
## v0.5.3 (2026-10-05)
### Performance improvements

* perf(languagetool): enable pipeline caching ([`a3c7d52`](https://github.com/orateurhq/orateur/commit/a3c7d52d339d778440825d8b061682eeed8ab6b4))
## v0.5.2 (2026-10-05)
### Chores

* chore(aur): update orateur-desktop-bin to 0.5.0 ([`86506f1`](https://github.com/orateurhq/orateur/commit/86506f101d2b2f08489111cdd8fa147804b5bfee))
## v0.5.1 (2026-10-05)
### Bug fixes

* fix: drop a dead input device instead of stalling the evdev loop ([`987b3f3`](https://github.com/orateurhq/orateur/commit/987b3f38e86e998f6a4e99dba716b0711638cd7c))### Build system

* build(desktop): import tauri::Manager for the macOS NSPanel path ([`656109e`](https://github.com/orateurhq/orateur/commit/656109e38c3008072c7d7e9a744b1bac2f4e65d3))### Chores

* chore: bump desktop version to 0.5.0 [skip ci] ([`6d5159b`](https://github.com/orateurhq/orateur/commit/6d5159b5f864b2f9787dea78a942bbbbe6d58dc5))
## v0.5.0 (2026-10-05)
### Features

* feat: run LanguageTool in Docker so nothing is installed on the machine ([`d99d9e4`](https://github.com/orateurhq/orateur/commit/d99d9e455289c5552e43ae64add11cb728df99b5))
## v0.4.1 (2026-10-05)
### Bug fixes

* fix: launch LanguageTool through the distro wrapper, not a bare jar ([`2309d02`](https://github.com/orateurhq/orateur/commit/2309d02b8069d9cf1e3316a17855ca17853c2bb0))
## v0.4.0 (2026-10-05)
### Features

* feat: optional local LanguageTool HTTP server ([`efb4b8a`](https://github.com/orateurhq/orateur/commit/efb4b8a07cde496c0da9e25ea49a2e0290293bdc))
## v0.3.0 (2026-05-18)
### Chores

* chore: bump desktop version to 0.2.2 [skip ci] ([`5f374e6`](https://github.com/orateurhq/orateur/commit/5f374e646ce01833cae1e7f847e4812d50ab9f85))### Features

* feat: tts language detection and automatic voice selection ([`4343543`](https://github.com/orateurhq/orateur/commit/434354397dbe5c6570734f610e3a0f4dba202d33))### Unknown

* Update to 0.2.2 ([`f5c459d`](https://github.com/orateurhq/orateur/commit/f5c459d87a47deacd083addf07c0ef372c66c72a))
* Shortcut for restart ([`fe597db`](https://github.com/orateurhq/orateur/commit/fe597db4eae4735f7b2428c07e74d2b3addc8ade))
* Improve notificaiton ([`ca80d72`](https://github.com/orateurhq/orateur/commit/ca80d7216398a989e92c1bd09bd725b5d03ed5bb))
* Add restart ability ([`2b5a828`](https://github.com/orateurhq/orateur/commit/2b5a828acf207fa413c789d58012128a5d6da756))
## v0.2.2 (2026-04-06)
### Continuous integration

* ci: avoid downloading nvidia deps ([`6ac5aa2`](https://github.com/orateurhq/orateur/commit/6ac5aa25b09d7ec625f5e2a9b40433d73abd73f9))
## v0.2.1 (2026-04-06)
### Continuous integration

* ci: cleanup and keep only auto deploy ([`93cf75d`](https://github.com/orateurhq/orateur/commit/93cf75dfdd11bf05311282f4cdcc9d63988b97a9))
## v0.2.0 (2026-04-06)
### Continuous integration

* ci: automatic release fixes ([`c34acdd`](https://github.com/orateurhq/orateur/commit/c34acdd18c23c82c0c8d1716bb3c0b4090832e1f))
* ci: build binaries tauri ([`4930b03`](https://github.com/orateurhq/orateur/commit/4930b03ab374e3c12f01034d521fc74bbec1e2ed))
* ci: fix it ([`6c517b3`](https://github.com/orateurhq/orateur/commit/6c517b3a733375b523fc9091b2a8cb771908d9f9))
* ci: update for automatic release ([`5fcb3c3`](https://github.com/orateurhq/orateur/commit/5fcb3c307285b0955044bbfc155c4b288ab46437))### Documentation

* docs: remove logo ([`825eb5c`](https://github.com/orateurhq/orateur/commit/825eb5c316dca2e8ddc46a2d5b3758daf107032a))
* docs: add documentation (#2) ([`ea0b356`](https://github.com/orateurhq/orateur/commit/ea0b3561d3a3fa01e0e5975fffcace4b7d69426f))### Features

* feat: cleanup the settings app ([`3fd7a77`](https://github.com/orateurhq/orateur/commit/3fd7a77075e81d3285d8681023d8c8bae3904cac))
* feat: check for updates ([`8a4bd21`](https://github.com/orateurhq/orateur/commit/8a4bd2139518f422eb23924721a047dd72b62a5f))### Unknown

* precommit ([`4a12733`](https://github.com/orateurhq/orateur/commit/4a12733e9afa0f53873a9b9bbf2fafec3eff4a89))
* typecheck and cleanup ([`a331568`](https://github.com/orateurhq/orateur/commit/a3315680f125c589b42dae8d8df7da05fc40e822))
* semantic release ([`60475ee`](https://github.com/orateurhq/orateur/commit/60475ee79efb9b240e2a84f4b93ca22f2f5ec40a))
* All in one beautiful solution ([`4605440`](https://github.com/orateurhq/orateur/commit/46054409ef283bd5b4145e8031a973430558bbe3))
* App install script ([`76ca073`](https://github.com/orateurhq/orateur/commit/76ca0735d18ba64a9197b2cca89dfd40005a9119))
* logo updates ([`e9767a8`](https://github.com/orateurhq/orateur/commit/e9767a8d7ce62fd57be145ffe4333557e30fe1d6))
* TTS mac working ([`3b74b22`](https://github.com/orateurhq/orateur/commit/3b74b22261a1218f4b322e7eb57da7b42f18ab22))
* Automatic start and setup orateur on desktop app ([`e639114`](https://github.com/orateurhq/orateur/commit/e639114bf547237d6b6a45606a5fda3c3bd82fcd))
## v0.1.3 (2026-04-04)
### Chores

* chore: release v0.1.3 ([`49d8904`](https://github.com/orateurhq/orateur/commit/49d89047b4ae64d400e884dd1196b0fdb0b3a886))### Unknown

* Release pipeline ([`c3b1a8a`](https://github.com/orateurhq/orateur/commit/c3b1a8ad446d06721bac84de5147d58f1cf4ec23))
## v0.1.2 (2026-04-04)
### Unknown

* Fix release ([`7f4f45d`](https://github.com/orateurhq/orateur/commit/7f4f45da004cd498358dc33803400e2f473ac6b1))
## v0.1.1 (2026-04-04)
### Unknown

* Update deployment ([`babfc38`](https://github.com/orateurhq/orateur/commit/babfc38fe797bfe1e452844f1b80bf8164df27f0))
## v0.1.0 (2026-04-04)
### Unknown

* installation app ([`a738d6f`](https://github.com/orateurhq/orateur/commit/a738d6fa739b8d83720950c6c99284fda41e93fb))
* WORKING ([`baaa505`](https://github.com/orateurhq/orateur/commit/baaa50527e6a10e26a1f6cfcfa6cdde1ae8dee1c))
* Here it goes ([`7760d83`](https://github.com/orateurhq/orateur/commit/7760d83b15056d00c3b2cdb077f2b91c5f69c6d2))
* Final changes ([`b899c02`](https://github.com/orateurhq/orateur/commit/b899c02f694d1b40c8c7f3e547e1bf33832a731d))
* Improvement UI ([`1c07f44`](https://github.com/orateurhq/orateur/commit/1c07f446ec88f7080b85f2dae3d79aed246c6df3))
* works on mac ([`b9c8f17`](https://github.com/orateurhq/orateur/commit/b9c8f1709879ffe96b299708af6df402d29f95df))
* WIP ([`ceeeac5`](https://github.com/orateurhq/orateur/commit/ceeeac5624e24c45d81da19ab2c4c7e3efe06767))
* Allow stop audio playing TTS ([`97f8826`](https://github.com/orateurhq/orateur/commit/97f88268222dafc1cc403ad5bf2e93e0dd4fc7e9))
* Doc update ([`f65e6d2`](https://github.com/orateurhq/orateur/commit/f65e6d20e46ccf92baca1a47209dbbabc0f33047))
* support apple m ship ([`ee94259`](https://github.com/orateurhq/orateur/commit/ee942596d54712bc0af2e1b96be28affd3a99feb))
* shortcut support macos windows ([`70f9724`](https://github.com/orateurhq/orateur/commit/70f97247c318b10796cca360302a9167f88ad995))
* Fix binnary ([`1a84ffd`](https://github.com/orateurhq/orateur/commit/1a84ffd0210b3f49f95cac88ef66e9753fca3f5d))
* Fix env and python usage ([`be92fca`](https://github.com/orateurhq/orateur/commit/be92fca89addbfe1436cdb5729b3dec2ad97f0b6))
* Improve support quickshell ([`b2b4562`](https://github.com/orateurhq/orateur/commit/b2b45627afe55754f294a3be354227664940a34e))
* Introduce UI quickshell and only 1 service to rule them all ([`8a45baa`](https://github.com/orateurhq/orateur/commit/8a45baaaf0d670f51afde078a4886519cea90125))
* MCP server are on ([`d467c04`](https://github.com/orateurhq/orateur/commit/d467c04dd7655a95fdaaaccac26e25d97ffb07ab))
* Add more logging ([`f4ccbac`](https://github.com/orateurhq/orateur/commit/f4ccbac9a7ea51f61e6b2b24d7a32b9878dbb316))
* Create LICENSE ([`c777d1f`](https://github.com/orateurhq/orateur/commit/c777d1f60baf3f1847e28f2935d67a286f0389e3))
* Initial commit ([`e1177e1`](https://github.com/orateurhq/orateur/commit/e1177e15a4575c57e563b167b95a8c94b125612f))
