---
name: ragnarok-bios-6systems-fix
description: "8/4: fixed the 6 systems failing the Missing BIOS Check (Dreamcast, Neo Geo, Neo Geo CD, Nintendo DS, Saturn, Sega CD). The check = ragnarok-systems embedded DB, NOT Cole's manifest. Only 3 real gaps; baked correct files + manifest into build source, verified GREEN."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T14:22:24.966Z
---

# 🎮 BIOS check fix — 6 systems (2026-08-04). BAKED into build source, verified.

## What the "Missing BIOS Check" screen actually is (crucial — I nearly fixed the wrong thing)
The screen Cole photographed (says **MISSING / UNTESTED**) is the standard ROCKNIX checker:
`packages/rocknix/sources/scripts/ragnarok-systems` — an **embedded per-system bios database**
(`systems` dict, `biosFiles`=[{md5,file}], lines ~16-210). Reads files at **`/storage/roms/bios/<file>`**
(prefix=`/storage/roms`). Status: **MISSING**=file absent · **UNTESTED**=present but md5 ≠ DB md5.
⚠️ This is NOT Cole's `ragnarok-bios-check` (that one is his own checker vs `bios.manifest`,
statuses MISSING/CORRUPT/OK). The DB md5s in `ragnarok-systems` are the real "green" targets.

## The reconcile (build's shipped bios vs the check DB) — only 3 gaps
Everything else was ALREADY correct: Neo Geo CD (all 10 neocd files), Nintendo DS (firmware.bin
any-md5-ok + bios7.bin df692a80 + bios9.bin a392174e), Sega Saturn (sega_101 + mpr-17933 +
mpr-18811-mx.ic1 + mpr-19367-mx.ic1 + saturn_bios), Sega CD E/J. The gaps:
1. **Dreamcast** `bios/dc_boot.bin` (e10c53c2f8b90bab96ead2d368858623) + `bios/dc_flash.bin`
   (0a93f7940c455905bea6e392dfde92a4) — ABSENT at the check's path (check reads bios ROOT; build
   only had `dc/dc_boot.bin`).
2. **Neo Geo** `bios/neogeo.zip` — build had 00dad01a, check wants **dffb72f116d36d025068b23970a4f6df**.
3. **Sega CD** `bios/bios_CD_U.bin` — build had 2efd74e3, check wants **854b9150240a198070150e4566ae1290**.
   (⚠️ Saturn does NOT need stvbios.zip per the DB — his screen showing it was his older on-device DB.)

## Where the right files came from (Abdess/retrobios on GitHub — MD5-verified pack)
- neogeo.zip dffb72f1 = `bios/SNK/Neo Geo/.variants/neogeo.zip.fc398ab4` (1862445 B)
- bios_CD_U.bin 854b9150 = `bios/Sega/Mega CD/.variants/bios_CD_U.bin.5adb6c3a`
- dc_boot.bin/dc_flash.bin = the canonical Dreamcast/dc_boot.bin, dc_flash.bin
- Downloaded set staged at **`F:\Files\Ragnarok-BIOS-downloaded\`** (for the other instance / card copy).
- GitHub API tree: `api.github.com/repos/Abdess/retrobios/git/trees/main?recursive=1` (10037 entries).

## BAKED (survives clean flash) — verified
Package `packages/ragnarok/ragnarok-bios/`. `package.mk` does `cp -r sources/bios` (copies the whole
tree by dir, so new files auto-ship) + copies `bios.manifest`. I:
- Copied the 4 correct files into `sources/bios/` at the check's paths (root) AND `sources/bios/dc/`
  (belt+suspenders for the emulator).
- Updated `sources/bios.manifest` (now **542 entries; verified ok=542 bad=0 missing=0**). Backup at
  `sources/bios.manifest.bak-biosfix`.
- Re-verified: all 4 GREEN vs the ragnarok-systems DB.
- The seeder `system.d/ragnarok-bios-install.service` (After=storage.mount, Requires=storage.mount,
  **Before=emustation.service**) already runs BEFORE ES = the "loads before EmulationStation" fix.

## ✅ LIVE GAME CARD FIXED DIRECTLY (8/4, this PC) — no flash needed to get correct bios
The 476GB SanDisk **GameCard mounts as `E:`**; its `bios\` folder = the device's `/storage/roms/bios`.
Diffed `E:\bios` vs the corrected build source (`.../ragnarok-bios/sources/bios`, 542 files): **424 already
correct, 118 missing/wrong**. Deployed **112** (skipped 4 `_conflict/*` merge junk + `SGB1.sfc`/`SGB2.sfc`
because the card has them as valid FOLDER-format program.rom+boot.rom, source has single .sfc — didn't
clobber a working niche setup). **All 112 verified byte-perfect on the card.** Now correct on the live card:
neogeo.zip=dffb72f1, bios_CD_U.bin=854b9150, dc_boot.bin+dc_flash.bin at bios ROOT + dc/dc_flash.bin=0a93f794.
Method (WSL can't write E: — phantom /mnt/e): WSL stage needed files → C: scratchpad → **PowerShell robocopy
→ E:\bios** (Windows-native, per [[ragnarok-card-system-truncated]]). Games never touched. So the
copy-if-absent caveat below is MOOT for this card — it's already right without a reflash.

## 🟢 8/4 later: card aligned to COLE'S RetroArch pack (his ground truth) — check-DB is inconsistent
Cole reported DS/NeoGeo/NeoGeoCD/Saturn still failing on the handheld after the card fix, and pointed me to
his own full pack: **`F:\Files\RetroarchSystemFiles.zip`** (8.3GB, `Retroarch-System/<Core>.zip` nested per
core — the bios grouped by manufacturer/core; extract the nested core zip you need). Compared it file-by-file
to `E:\bios`: **DS, NeoGeoCD, Saturn already MATCHED his pack** (his known-good working bios). Only diffs:
- Added missing **`dsi_firmware.bin`** (87909013) + **`dsi_nand.bin`** (3271ae43) from his pack.
- **`neogeo.zip`**: set to his Geolith file **`00dad01a`** (universal working neogeo); backup of the
  check-DB's `dffb72f1` saved at `E:\bios\neogeo.zip.bak-checkscreen-dffb72f1`.

⚠️ **KEY: the `ragnarok-systems` check DB is INCONSISTENT with real/working bios** — it demands non-standard
hashes that no standard dump matches, so the CHECK SCREEN can show red even when bios are correct + games run:
- neogeo.zip: DB wants `dffb72f1`, but Geolith core (his pack) uses `00dad01a`. Same file, can't satisfy both.
- DS `dsi_bios7.bin`/`dsi_bios9.bin`: DB wants `559dae4e`/`87b665fc`, every real dump (+ his pack) = `322ceeaf`/`23031f25`.
So "green check screen" vs "games actually work" CONFLICT for these. Chose games-work (his pack) per his order
"use my RetroArch system files." Real fix for the check screen = correct the DB in `packages/rocknix/sources/
scripts/ragnarok-systems` to the standard hashes (OS-side/source, not a card-file swap). Cole was up ~30h;
deferred the check-DB cleanup. [[ragnarok-scrape-quota-and-media-optimization]]

## ⚠️ CAVEATS (honest)
- **copy-if-absent:** the seeder never overwrites an existing file (never clobbers user bios). So this
  fully takes effect on a **FRESH flash / first boot**. On an existing /storage that already has a
  wrong shipped neogeo.zip/bios_CD_U.bin, the seed won't replace it — needs a clean flash (Cole is
  reflashing anyway for the boot problem). [RESOLVED for the live E: card 8/4 — see section above.]
- Source-only bake; ships on the next `make image` (accumulate whole list first — [[ragnarok-complete-image-bake]]).
See [[ragnarok-romfolder-button]] [[gamecard-bios-state]] [[master-the-build]].
