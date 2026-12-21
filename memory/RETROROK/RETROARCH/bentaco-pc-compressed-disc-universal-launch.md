---
name: bentaco-pc-compressed-disc-universal-launch
description: "PC RETROROK: universal transparent .7z/.zip disc launch — wrapper extracts to scratch + repairs broken cues; 54 disc systems routed; Cole's files never touched"
metadata:
  node_type: memory
  type: project
  originSessionId: e6083e7c-f698-4c40-ae79-6feb9a44ca04
  modified: 2026-08-11T08:34:52.051Z
---

**Goal (Cole, verbatim intent):** RetroBat + RetroArch read/play EVERY compressed disc game (.7z/.zip holding .cue+.iso/.bin, .gdi+tracks) for ANY system present or future (PS2/PS3/Xbox/anything) **automatically, files stay zipped, NO converting, NO permanent unzip** — like his handheld. Auto-extract to throwaway scratch = OK; converting to CHD or him manually extracting = NOT.

**Root cause found 8/11:** RetroArch's VFS extracts only the single requested file from an archive (the .cue), not its companion .iso → multi-file disc crash. ALSO some archives ship a **broken .cue** whose `FILE "..."` line names an .iso that doesn't exist (e.g. Ballz 3DO: cue says `...[65283 R1J].iso`, real file is `...[!].iso`). Handheld Opera shrugs it off; Windows Opera fails. This is a whole CLASS of bug, not one game.

**The fix (LIVE + verified):**
1. **Wrapper** `C:\RetroBat\system\tools\ragnarok\RagnarokLaunch.cs` → compiled to `C:\RetroBat\emulationstation\RagnarokLaunch.exe` (9216 bytes). Build: `csc.exe -nologo -target:winexe -out:RagnarokLaunch.exe RagnarokLaunch.cs` (csc at `C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe`; use **dash** options — MSYS mangles `/nologo` into a path). It: finds `-rom`; if `.7z/.zip` AND `ArchiveHoldsDisc` (7za lists .cue/.gdi/.iso/.m3u/.ccd — .bin excluded so MAME zips pass through) → extracts WHOLE archive to `%TEMP%\ragnarok_disc_<guid>`, picks primary (.m3u>.cue>.gdi>.ccd>.iso>.chd), **`FixSheet()` repairs the scratch cue/gdi/ccd** (literal-replaces any FILE ref whose file is missing with the real data file, in order), swaps only `-rom` in the exact original cmdline, runs emulatorLauncher.exe, deletes scratch in `finally`. **Cole's .7z is NEVER modified — scratch only.**
2. **Router** `C:\es-build\patches\ragnarok-route-disc-launcher.py` — UNIVERSAL: any system whose `<extension>` lists a real disc marker (.cue/.gdi/.iso/.ccd/.m3u — NOT .chd, which we injected everywhere) gets `emulatorLauncher.exe`→`RagnarokLaunch.exe`. Ran 8/11: **54 disc systems routed** (psx ps2 ps3 ps4 xbox xbox360 dreamcast saturn gamecube wii wiiu psp psvita 3ds pcenginecd megacd jaguarcd cdi pcfx amiga* dos etc.) on LIVE + TEMPLATE. 3do+neogeocd were already routed. Cartridge/arcade (snes nes gba megadrive n64 mame fbneo pcengine) left on native emulatorLauncher — they already work via RetroArch native .zip.

**Verified:** cue-repair proven with Python matching C# `.Replace` semantics — Ballz cue BEFORE→`[65283 R1J].iso` (missing), AFTER→`[!].iso` (real, present). Compile clean.

**Activation:** 3DO was already wired → new wrapper active immediately, test Ballz with NO restart. Other 52 systems need ONE ES restart to load new es_systems.cfg (WARN + WAIT for his go — fullscreen rule [[bentaco-warn-before-launching-pc]]).

**Anti-revert:** patched LIVE + TEMPLATE (`...\system\templates\emulationstation\es_systems.cfg`). Patchers live in `C:\es-build\patches\` (`ragnarok-detect-all-formats.py` + `ragnarok-route-disc-launcher.py`) — must run at install time for RETROROK installer. Backups: `es_systems.cfg.pre-route2`.

**Left:** confirm Ballz boots; then real-play a PS1/PS2/Dreamcast .7z; RetroArch-side (template retroarch.cfg, playlists, Online Updater). Constraints: [[bentaco-dont-lecture-copyright]] · never touch F:\roms/GameCard/E:\ 4TB except copy FROM.
