---
name: bentaco-pc-retroarch-playlists-fixed
description: "PC RetroBat — how Cole's RetroArch playlists were rebuilt (30,012 games, all systems, real CRCs, deduped) and WHY the scan/hand-CRC approaches failed"
metadata: 
  node_type: memory
  type: project
  originSessionId: d323d8c8-d7c9-4ecc-81b5-9b9565a6c98a
  modified: 2026-08-10T00:02:27.202Z
---

**2026-08-09 (all-day session): rebuilt Cole's PC RetroArch playlists to his REAL library — 30,012 games across all ~37 systems, deduped, real CRCs.** Generator: `...\fa269369-...\scratchpad\gen_playlists_v3.py`. Output → `C:\RetroBat\emulators\retroarch\playlists\`. Backup of the old ones at `playlists\_backup-20260809-190307\` (29 files).

**Cole counts ROM FILES ON DISK (~29,600–30,000), NOT scraped gamelist entries (28,346).** Source playlists from the actual files, not gamelists — gamelists undercount (unscraped/variant roms on disk aren't all listed). v3 does `os.walk` on `os.path.realpath(C:\RetroBat\roms\<sys>)` (junction → E:\roms\<Name>; **git-bash `find` does NOT cross the junction, Python does**), excludes media/images/manuals/videos dirs + non-rom exts, dedups by path.

**REAL crc32 is mandatory** — RetroArch's Explore + thumbnails only show entries whose crc32 matches its RDB database; a fake `00000000`/`DETECT` crc = playable but INVISIBLE in Explore (that's why Explore "By System Name" showed only 7). VERIFIED: the CRC32 stored inside each ROM zip == RetroArch's own scanned CRC (Genesis/GBA 120/120, SNES 116/119). So compute offline: `.zip` → stored inner-file CRC (zipfile central dir, skip media entries); raw carts → `binascii.crc32` of file bytes. Disc systems (psx, saturn, dreamcast, psp, 3do, megacd, pcenginecd, neogeocd) match by SERIAL not CRC → left `DETECT`. **3DO + Neo Geo CD roms are `.7z`** (had to add `.7z` to the disc-ok set or they came up empty).

**SNES Hacks is a SEPARATE system/playlist** (Cole: separate carousel section) — `snesh` → its own `Nintendo - Super Nintendo Entertainment System Hacks.lpl`, NOT merged into SNES.

**Two dead-ends that already burned Cole (do NOT repeat):**
1. RetroArch's own **"Scan This Directory"** on C:\RetroBat\roms → duplicated to ~111,418 (scanned media .png as games + clones) AND the games wouldn't launch. `roms.lpl` (the 111k) = that scan; deleted.
2. **Games do NOT launch from RetroArch's own playlists in RetroBat** — es_systems.cfg launches every game through `emulatorLauncher.exe -core %CORE%`. Loading from RetroArch's internal playlist skips that → no/wrong core → dead. RetroArch playlists here are ONLY for browsing + Online Updater; **Cole plays from EmulationStation.** Never tell him to launch from RetroArch's playlist.

**Online Updater note:** Core Info, Cheats, Databases, Assets, Overlays, Shaders are GLOBAL downloads — work without any playlists. Only thumbnails are per-playlist/per-crc.

Related: [[bentaco-pc-retrobat-working-and-controller]] [[bentaco-pc-es-custom-build-deployed]] [[retroarch-online-updater-fix]]
