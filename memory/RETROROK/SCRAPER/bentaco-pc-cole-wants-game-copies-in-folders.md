---
name: bentaco-pc-cole-wants-game-copies-in-folders
description: "⛔ REVERSED 8/13 — the 'copy games into folders' plan was WRONG and I saved it wrong. Cole does NOT want copies, never did. His day-one requirement: a SHIPPABLE SOFTWARE find-all-games capability in RETROROK (RetroBat+RetroArch merged) that finds ALL games — every format, every subfolder — on ANY install, games staying where they sit, found by the PATCH, NEVER copied. Base already built = ragnarok-detect-all-formats.py. (Legacy filename kept only for [[link]] integrity — the name lies, read the body.)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 91b8ceaa-b0f9-43cf-8c4d-c7477e4770b1
  modified: 2026-08-31T21:43:01.190Z
---

# 🔴⭐ WHY TWO ROM FOLDERS + THE REAL COUNT (Cole hammered this 2026-08-31 — I must KNOW it)

**HIS REAL LIBRARY = ~40,822 games (almost 41,000) — COLE'S EYES, REPEATEDLY. Believe him, NOT 39k/38k.** = main `E:\roms\<sys>` (~29,431 = the ~29k gamelists show) + `E:\roms\New roms\<sys>` (~10,935). Biggest single = arcade ~7,747.

**WHY he keeps TWO separate folder-trees of whole systems (the reason BEYOND dedup — his "find anywhere"):** it is the DELIBERATE PROOF of RETROROK's core promise — the shipped software must **FIND EVERY GAME ANYWHERE on a user's drive, in ANY folder/layout, WITHOUT moving files or repointing paths.** `New roms` is a second, differently-located set of whole systems; the find-anywhere engine (ES `SystemData.cpp` `loadFolderData`, §below) has to sweep it into ALL GAMES. It working proves a STRANGER's scattered games all get found on THEIR machine. His-eyes 8/26: ALL GAMES 29,404 → 39,841 with New roms merged, es_systems.cfg UNTOUCHED, 0 files moved. **This is NOT a dedup artifact.** (Related-but-separate: main folders got bloated with dupes → he's rebuilding clean deduped sets in New roms to swap in later — that's the dedup piece, not the core reason for two folders.)

**THE COUNT SWING (~41k → ~38/39k → up → down → up) = the KNOWN "All Games count jumps" BUG, root-caused 2026-08-27, NOT the real total dropping:** launch-time DRIVE-READINESS race — E: USB SSD not awake the instant ES scans → a whole system (e.g. psx) logs "path does not exist" and DROPS → count dips → back next launch (disk read is a CONSISTENT ~40,517 = data fine). PARTIAL fix applied (USB selective-suspend OFF + disk-sleep Never); ⛔ the REAL fix — "wait for E: ready before ES/RetroBat scans" — is **NOT built** = why it still swings. Cole suspects an instance left it stuck lower. ⛔ 40,366/40,517/39,841/37,883 = mid-extraction/mid-dip snapshots BELOW ~40,822 — do NOT cite as his total. ⛔⛔ `GameListOnly=1`/`ParseGamelistOnly=true` BANNED (locks to ~29,465, drops New roms). Full: [[RAGNAROK-RETROROK-MASTER-BUILD-BIBLE]] §0/B.1 + [[bentaco-pc-retroarch-playlists-fixed]] + DAILY-LOG 8/27 & 8/31. ⛔ games in a messed-up state now → do NOT re-count the live disk.

---

# ⛔ SUPERSEDED — "copies into folders" was WRONG (Cole 8/13). The name lies; read this.

**THE CORRECTION (Cole 8/13, furious I'd built per-machine hacks — symlinks/junctions/copies — instead of the real thing):** Cole does **NOT** want games copied into `C:\RetroBat\roms\<sys>`. He never wanted a per-machine solution. The WHOLE POINT — his requirement from **day one / "second one"** — is a **SOFTWARE PATCH built into the product** that **FINDS all games wherever they are**, so **every copy of RETROROK he ships finds all games on THAT stranger's machine**. His words: *"the whole point is it finds the games through a patch and doesn't make me have to fucking copy them"* · *"every install I ship out… finding all games on their system, and you go and build it just for my fucking PC."* He was angriest that I **didn't read the project first** and that I'd **saved the requirement wrong** (this file) — both now fixed ([[know-the-system-before-you-touch-it]] skill hardened 8/13).

## ✅ 8/26 — THE FIND-ANYWHERE ENGINE IS BUILT + PROVEN (this day-one ask is DONE on the ES side)
The recursive/find-anywhere piece now EXISTS in the EmulationStation source, compiled into the shipped exe — NOT a per-machine hack, NOT hardcoded to any folder name. `E:\es-build\es-stable\es-app\src\SystemData.cpp` `loadFolderData` (after `populateFolder`): each system takes its OWN name, sweeps EVERY immediate subfolder of the roms root, and if it finds a same-named `<system>` folder there (e.g. `New roms/SNES`, or ANY collection folder) it merges those games into the system + ALL GAMES. General code — a stranger's install with a "Backup" folder full of systems would get found too. **PROVEN (Cole's eyes 8/26):** his re-downloaded sets in `E:\roms\New roms` (25 whole systems, ~10k games) got swept into ALL GAMES with **ZERO files moved and es_systems.cfg UNTOUCHED** (no repoint) — the tile climbed **29,404 → 39,841** live. Recompiled exe hash `652B91D5` (6,554,112 B), deployed to all 3 copies (live + guard-golden `emulationstation-ragnarok-golden.exe` + `_Ragnarok-Restore`) so `ragnarok-es-guard.bat` won't revert it. ⚠️ COUNT 39,841 is WITH New roms swept in (climbing as disc extraction finishes) — this is a DIFFERENT context from the pre-New-roms main-library 29,519; don't confuse them. RetroArch side of "find all games" = separate, still via ES as the browser. Full detail: DAILY-LOG 8/26. [[bentaco-retrorok-master-build-plan]]

## The architecture — get this right
- **RETROROK = RetroBat + RetroArch merging into ONE product** [[bentaco-retrorok-master-build-plan]]. Find-all-games lives in THAT software, shippable — not on his PC.
- **The shippable feature = find ALL games:** every FORMAT (`.7z .zip .rar .gz .chd` … — **`ragnarok-detect-all-formats.py`** already injects these into every es_systems `<extension>`, live+template = the base that made ES/RA jump from ~18k to all games) **AND every SUBFOLDER** (recursive scan — the missing piece that catches games nested in `Extras` / `Classic Game` / `Featured Games` / `Find by letter` / etc.). Works on ANY install, whatever games are present. **RetroArch gets the same** (Cole: "and Retro Arc").
- **Games stay where they sit, found by the software — NEVER copied.** On HIS machine games live on `E:\roms`; the `C:\RetroBat\roms` bridge to them is HIS personal config, not the product. Copies (duplicating 15GB) are the WRONG bridge.
- ⛔ **A symlink / junction / copy / hand-edited config on his PC is NOT the fix** — it dies the second the product leaves his drive. [[know-the-system-before-you-touch-it]] rule 6: "would this work on a stranger's fresh install?"

## Cleanup owed from the wrong approach (do it PROPERLY, not hastily)
- `C:\RetroBat\roms\megacd` was turned into a REAL folder with **62 copied Sega CD games (~15GB)** on 8/11 — the one real copy that actually happened. **Verified 8/13: all 62 are redundant** (also on `E:\roms\sega cd` + `E:\roms\Sega Sega CD` under No-Intro names, 0 unique). Undo it when we do the games work → restore find-via-software, reclaim 15GB. Do NOT hastily delete his games; fold it into the correct software fix.
- I created + then removed a `megacd\Sega CD Classics` junction 8/13 (a per-machine hack — gone).

## Still-valid data
- ~36 systems (SNES Hacks = the 37th, separate). He counts **ROM FILES ON DISK**, not gamelist entries. **Verified 8/13: 29,453 games / 36 systems** recursive (subfolders included). [[bentaco-pc-scraper-fix-and-count-0813]]
- His E:\roms Sega CD is split across two folders (`sega cd` 57 + `Sega Sega CD` 25 = 58 unique) — messy, his call how to consolidate; do it on E: only if HE directs, never unasked.

## ⛔ SAFETY (still true)
`E:\roms` is his 4TB **master** — the software FINDS games there; do NOT move / delete / rename E: masters.

Links: [[bentaco-retrorok-master-build-plan]] [[bentaco-pc-retrobat-games-fix]] [[know-the-system-before-you-touch-it]] [[bentaco-pc-scraper-fix-and-count-0813]] [[ragnarok-newpc-drive-map]]
