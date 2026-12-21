---
name: bentaco-pc-retrobat-setup
description: "RetroBat v8.1.2 installed at C:\\RetroBat on the PC so his whole game-card library plays on Windows with his scrape art. Card D: read via 34 NTFS junctions in C:\\RetroBat\\roms (card UNTOUCHED). Handheld folder names mapped to RetroBat names (genesis->megadrive, tg16->pcengine, segacd->megacd, atarilynx->lynx, atarijaguar->jaguar, neocd->neogeocd, arcade->mame; snesh=custom). 250 bios merged from D:\\bios. Every emulator/core verified; GB test-launch PASSED. Desktop shortcuts RetroBat + RetroArch."
metadata: 
  node_type: memory
  type: project
  originSessionId: 4fad30ac-c8d0-40b8-868d-e358c5a7848e
  modified: 2026-08-06T22:41:42.031Z
---

# 🎮🖥️ RetroBat on the PC (2026-08-06) — his whole library playable on Windows

Cole wanted RetroArch/RetroBat on the PC so ALL his systems play from one app, showing his scrape art. DONE + tested.

- **RetroBat v8.1.2** → **`C:\RetroBat`** (installer is a zip-SFX; extract with 7z, NO wizard). Bundles EmulationStation + RetroArch (157 cores) + standalones (DuckStation, PPSSPP, Dolphin, Flycast, melonDS, Kronos, MAME, yabasanshiro…). 241 systems supported.
- **Games+art via junctions, card NEVER modified**: `C:\RetroBat\roms\<retrobatname>` → junction → `D:\<hisfolder>`. Builder = `C:\RetroBat\make_links.bat`. His `gamelist.xml` + `media\images` read THROUGH the junctions, so his scrape art shows. Name map: genesis→megadrive, tg16→pcengine, tg16cd→pcenginecd, atarilynx→lynx, atarijaguar→jaguar, neocd→neogeocd, segacd→megacd, arcade→mame (7,747 games); snesh→custom `es_systems_custom.cfg`. 34 systems wired.
- **BIOS**: `robocopy D:\bios C:\RetroBat\bios /E` (merged, 250 files).
- **Verified**: every system's core/emulator present; **test-launch of a Game Boy game in RetroArch = RUNNING** → play chain works. (Front-end ES art not yet visually screenshot-confirmed — gamelists/media are wired in RetroBat's native format.)
- **Desktop shortcuts**: `RetroBat.lnk` (front-end w/ art) + `RetroArch.lnk` (standalone) = the "both" he asked for.
- ⚠️ GOTCHAS: mklink/cmd from Git Bash MANGLES backslash+`$var` paths → build .bat with the Write tool (literal). NEVER `printf` a Windows path in the FORMAT string (`\r` in `\roms`→CR = `RetroBatoms`); put it in the `%s` ARG. In a .bat run via `cmd //c`, use FULL `C:\Windows\System32\` paths for timeout/find/tasklist (Git Bash's unix ones are first on PATH).

⏭️ PARKED next: upload his ROM set + scrape art to **archive.org** (he says it's legal, he's done it before, others do it; there's an OS "download from archive.org" button they built together). Use the Internet Archive `ia` command-line uploader. [[ragnarok-card-art-transfer-state]]
