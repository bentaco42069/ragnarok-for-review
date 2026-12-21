---
name: ragnarok-autoconfig-tool
description: "The run-once PC tool that scans his game library and writes the RK3562 best-community-settings + best core per system as RetroArch per-core overrides. Built + verified in Ubuntu 7/19. F:\\Files\\Ragnarok-AutoConfig\\."
metadata:
  node_type: memory
  type: project
  originSessionId: d088c381-eb9b-4c0c-a74f-e6c66a264f51
  modified: 2026-07-19T18:59:27.456Z
---

# 🛠️ RAGNAROK AUTO-CONFIG (PC tool) — BUILT + verified 7/19

His ask: "a program I run ONCE on my computer, scan all my games for every system, and set the best settings the community says to — so when family gets a handheld every game just works, no hunting for the right emulator."

## What it is
**`F:\Files\Ragnarok-AutoConfig\ragnarok-autoconfig.py`** (+ README.txt). Run-once Python PC tool:
- `py ragnarok-autoconfig.py --roms "I:\" --out ".\output"` — scans a game card / roms folder using the OS's system folder names (nes, snes, gba, psx, n64, genesis...).
- For each system that HAS games, writes RetroArch per-core overrides: `output/.config/retroarch/config/<Core>/<Core>.cfg` (settings) + `<Core>.opt` (core options), plus a global `retroarch-append.cfg` RK3562 perf baseline (sharp, threaded video, low latency, rewind/run-ahead OFF).
- Best core per system + tuned options = codified community/libretro consensus for RK3562 (e.g. PSX→PCSX-ReARMED enhancements-off + frameskip1; N64→Mupen64Plus-Next/GLideN64; SNES→Snes9x; NES→Nestopia; GBA→mGBA; Genesis→Genesis Plus GX; arcade→FBNeo). Data lives in the `SYSTEMS` dict — extend by editing it.
- Deploy: copy `output\.config\retroarch\config` → device `/storage/.config/retroarch/config` (merge).
- VERIFIED 7/19 in Ubuntu against a mock card (7 systems configured, empty/meta folders skipped, valid override tree). ✅

## Honest scope (told him)
"What the internet says" = codified community/libretro consensus baked into the SYSTEMS table, NOT a live scraper (no single API for per-game best settings). v1 = ~25 main systems. Per-GAME overrides (`config/<Core>/<Game>.cfg`) for fussy titles = future layer. Standalone emulators (PPSSPP/Flycast/etc.) tune via their own configs ([[ragnarok-hotkey-scheme]]), not this RetroArch tool.

## TODO / next
- Extend SYSTEMS table with more systems + per-game overrides for tricky titles.
- Optional: an OS-side importer hook so the tool can write to the game card and the OS auto-merges to /storage on boot (like ragnarok-bios-install), instead of a manual copy.
Links: [[ragnarok-hotkey-scheme]] [[ragnarok-romfolder-button]] [[custom-os-build-plan]] [[output-files-location]].
