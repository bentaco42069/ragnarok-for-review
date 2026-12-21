---
name: ragnarok-romfolder-button
description: "DONE 2026-07-19: the Tools buttons that set up a game card — 'Install ROM Directories and BIOS' (non-destructive) + 'Format Game Card' (wipes a blank card). Both create ROM folders from the OS's own es_systems.cfg AND install the 539-BIOS set. BIOS placement = central roms/bios per ROCKNIX."
metadata:
  node_type: memory
  type: project
  originSessionId: d088c381-eb9b-4c0c-a74f-e6c66a264f51
  modified: 2026-07-19T17:32:39.974Z
---

# 🎮 Game-card Tools buttons — BUILT 2026-07-19

## The architecture (his #1 rule — reiterated hard)
- **OS lives 100% on the internal eMMC chip, boots & fully works CARDLESS.** That is the whole reason this OS was forked from ROCKNIX. Pulling the card must NEVER affect the OS.
- **The card is ONLY a game card** = games + their BIOS, in the OS's folder names. Card out = no games, OS intact.
- So: don't clutter internal for games; the card is the library. (My earlier worry about "losing BIOS when card out" is moot — games are card-only by design and cardless=no-games is fine.)

## Two Tools buttons (in MOD_TOOLS, both read the OS's OWN es_systems.cfg → folders always match the build; ~120 systems)
Live in `projects/ROCKNIX/packages/misc/modules/sources/MOD_TOOLS/`, registered in `.../sources/gamelist.xml`:
1. **`Install ROM Directories and BIOS.sh`** (NEW, non-destructive — the one he wanted). Pick the card → creates every ROM system folder (mkdir -p, keeps existing) + installs all 539 BIOS into `bios/` **copy-if-absent** (never clobbers his games or own BIOS). Ends with an "awesome" summary. Rich `<desc>` so the ES **side window** explains it without pressing.
2. **`Format Game Card.sh`** (existing) — ERASES a blank/spare card, formats exFAT "GAMES", then folders + BIOS. Blurb clarified to say it wipes. For NEW cards only. (BIOS install baked in 7/19 too.)
Safety on both: refuse the OS disks (/, /storage, /flash, /boot); only list removable usb/mmc/sd; needs a pick.

## BIOS placement — checked ROCKNIX wiki (authoritative for HIS OS)
**ALL BIOS go in the central `roms/bios` folder** (with proper subfolders: `bios/dc`, `bios/PPSSPP`, `bios/neocd`, `bios/fbneo`, ...). Even Neo Geo / Naomi / Atomiswave → `roms/bios` per rocknix.org/systems/*. The "some go in the GAME folder" is true for OTHER firmwares (Batocera/RetroBat) + standalone MAME, NOT ROCKNIX. The shipped `ragnarok-bios` set (539 files + md5 manifest at `/usr/share/ragnarok/bios`) is already laid out that way. If he names a specific system that needs it in the game folder, special-case it — but ROCKNIX default = central bios.

## Existing BIOS pieces already in the build
`projects/ROCKNIX/packages/ragnarok/ragnarok-bios/`: 539 BIOS + `bios.manifest` (relpath|size|md5) → `/usr/share/ragnarok/bios`. `ragnarok-bios-install` service seeds INTERNAL `/storage/roms/bios` on boot (copy-if-absent). `ragnarok-bios-check` verifies vs manifest (green/red). The stock 4.7 folder-list reference img = F:\Files\RG43H_RGBox_EE4.7_20260427_EMMC_update.img — but USE es_systems.cfg (ROCKNIX names differ from ArkOS 4.7).

## STILL TODO
- Decide if the internal boot-time BIOS seed (`ragnarok-bios-install`) should be trimmed now that BIOS is card-only (saves eMMC space; his "don't waste" instinct). Left ON for now (safe fallback).
- Build + boot-test on hardware. Patch scripts: F:\Claude\work\patch_gamecard_bios.py, patch_gamelist_install.py, Install-ROM-Directories-and-BIOS.sh.
Links: [[ragnarok-emmc-never-wipe]] [[apply-fixes-be-proactive]] [[custom-os-build-plan]] [[wsl-no-approval-prompts]].
