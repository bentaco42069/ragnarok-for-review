---
name: ragnarok-0804-COMPLETE-BAKED-IMAGE
description: "8/4: BUILT + VERIFIED the complete baked image with EVERY revert fix in it — F:\\Files\\Ragnarok-BT-OS-RG43V-V.072915061518.img.gz (1.84GB). Flash a fresh card = ZERO reverts. This is the permanent 'baked into the build' deliverable Cole demanded after everything kept reverting on old-image cards."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T17:54:28.254Z
---

# 🏆💿 COMPLETE BAKED IMAGE — every revert fixed IN THE BUILD (2026-08-04)

## The deliverable
**`F:\Files\Ragnarok-BT-OS-RG43V-V.072915061518.img.gz`** (1,844,221,581 B ≈ 1.84 GB).
Built from current source via `make image` (as builder). Source WSL: `/home/builder/aurknix-build/target/`.
**Flash a fresh card from this = ZERO reverts.** This is the permanent fix; the live /storage deploy ([[ragnarok-0804-live-deploy-to-54]]) was the immediate relief.

## VERIFIED baked in the assembled image (not taking the build's word)
- **ES compiled from fully-patched source**: folder-art (DetailedContainer=1), keyboard-selector (ButtonComponent see-through=1), battery-in-sliders (GuiMenu RAG_BATTERY=1), + black-text/glossy, descriptions, dup-sliders — all patchers ran `DONE` in the clean build.
- **Theme gold = FFE066** (`.../es-theme-alekfull-nx/options/backgrounds/artflix.xml`).
- **font4g = NorseBold.otf** (`.../lang/en.xml`) — kills runic gibberish.
- **Calendar date-fill SHIPPED**: `usr/lib/autostart/common/050-ragnarok-date-fill` present.
- (Theme dir in image = `usr/share/themes/es-theme-alekfull-nx/` with `11/`, `options/`, `lang/`, `assets/`, `fonts/` directly — NO extra `theme/` subdir, unlike the build source tree.)

## ⚠️ Build gotchas hit (so next time is fast)
- **Clock skew** ("time stamp 0.49s in the future") failed `gamemode` at configure — transient WSL clock jitter during parallel build. `hwclock` is NOT installed in this WSL (my sync attempt no-op'd; I'm root though).
- **Half-extracted package**: the first abort left `btrfs-progs` missing `autogen.sh` (pre_configure fail).
- **FIX = clean only the failed package(s) + resume** (`./scripts/clean <pkg>` then `make image`) — the 400+ built packages stay cached, so resume is fast. Do NOT full-clean (2h+). Took 3 tries: gamemode → btrfs-progs → success.
- Build env: `cd /home/builder/aurknix-build; PROJECT=ROCKNIX DEVICE=RK356X ARCH=aarch64 make image` as `builder`. Script: `/home/builder/rag-image-build.sh`, log `rag-image-build.log`.

## Status of the 3 handhelds' images
This is the **RK3562** image (RG43V / RG43H / RG52 Mini). The RK3326 (R36S + R40XX) unified image is a SEPARATE build, still the on-hold port ([[ragnarok-subdevices-multichip]] [[ragnarok-multidevice-plan]]).
[[bake-and-save]] [[ragnarok-complete-image-bake]] [[ragnarok-image-filename]]
