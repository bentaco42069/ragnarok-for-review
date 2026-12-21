---
name: retroarch-online-updater-fix
description: "Why \"Update Core Info Files\" never worked on ROCKNIX/dArkOS/ArkOS — one upstream flag hides it entirely. Fixed + migrated in Ragnarok."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

# "Core info files never download" — SOLVED. It was never his install or his network.

He reported this on **ROCKNIX, dArkOS AND ArkOS**. Same bug three times because it's **one upstream default**.

## ROOT CAUSE (verified in RetroArch source, `menu/menu_displaylist.c:15294`)
```c
#ifdef HAVE_UPDATE_CORE_INFO
   if (settings->bools.menu_show_core_updater)
   {  ... MENU_ENUM_LABEL_UPDATE_CORE_INFO_FILES ... }
```
**"Update Core Info Files" is gated behind `menu_show_core_updater`, and upstream ships it `"false"` on EVERY device** (all 13 cfgs in the tree). The option wasn't failing — **it was never in the menu.** `HAVE_UPDATE_CORE_INFO=yes` is compiled in, so the code was there all along.

## SECOND BUG — the core URL
- `core_updater_buildbot_cores_url` is the **real** core-download URL (`configuration.c:1651` → `paths.network_buildbot_url`). Upstream ships it **EMPTY**.
- RetroArch's own default for **linux/aarch64 is also `""`** — `config.def.h` has cases for x86_64, x86, and `__arm__ && ARM_ARCH==7` (armhf), then falls through to empty. His RetroArch is **ELF 64-bit aarch64**.
- `buildbot.libretro.com/nightly/linux/` **does** publish **`aarch64`** (also armhf, armv7-neon-hf, x86, x86_64). Verified 2026-07-16.
- ⚠️ **`core_updater_buildbot_url` is NOT a recognised key** — it looks like the culprit (it said `armhf`) but RetroArch never reads it. Inert. Don't be fooled by it.
- `core_updater_buildbot_assets_url = "http://buildbot.libretro.com/assets/"` was **already correct** — `info.zip` comes from here (`FILE_PATH_CORE_INFO_ZIP`, arch-independent), fetched via `network_buildbot_assets_url` (menu_cbs_ok.c:5161).

## ❌ The old ArkOS "#24 core-info chown" fix DOES NOT APPLY — do not chase it
His fix list says *".info files owned root:root → RetroArch can't overwrite → deflate fails; chown them"*. **Wrong mechanism on this OS.** `/tmp/cores` is an **overlayfs**:
`lowerdir=/usr/lib/libretro` (ro) + `upperdir=/storage/cores` (writable, persistent) + `workdir=/storage/.tmp/cores-workdir`.
All six overlays (cores/assets/database/joypads/overlays/shaders) are **already enabled** in `rocknix.target.wants`; `tmpfiles.d/retroarch-userdirs.conf` creates the upper/work dirs 0777. **RetroArch could always write there and downloads always persisted.** Permissions were never the issue.

## FIXED 2026-07-16 (in `sources/RK356X/retroarch.cfg`)
`menu_show_core_updater="true"` · `core_updater_buildbot_cores_url` + `core_updater_buildbot_url` → `http://buildbot.libretro.com/nightly/linux/aarch64/latest/` · assets url kept.

## AND a migration service — this part is essential
**`/storage` SURVIVES a re-image**, and `chksysconfig` only does `rsync -a /usr/config/ /storage/.config` **when configs are MISSING**. So a unit that has booted once **keeps its old retroarch.cfg forever** — fixing the shipped default alone does **NOTHING** on his device. (Same reason "nix" kept coming back — see [[ragnarok-device-ssh]].) **This is also the answer to his question "won't a new disk image reset it?" — NO. That's the problem.**
`ragnarok-ra-updater-fix` (script in `rocknix/sources/scripts/`, unit in `rocknix/system.d/`, `enable_service` in `rocknix/package.mk`) migrates the live cfg **once** (marker `/storage/.config/ragnarok/.ra-updater-fixed`, so a later deliberate change of his is never stomped), fixes **retroarch32 too** (armhf for the 32-bit one), and clears a stale `core_info.cache`.

## Gotcha caught while writing it
**There is NO `storage.mount` unit** — `/storage` is mounted by the ROCKNIX init *before* systemd. My first unit had `After=storage.mount` + `RequiresMountsFor=/storage`, which would have silently stopped it from ever running. Correct ordering: `After=systemd-tmpfiles-setup.service`, `Before=rocknix-autostart.service`, `WantedBy=rocknix.target`.

## Caveat worth telling him
Enabling the Core Downloader means a downloaded nightly core lands in `/storage/cores` (the overlay's upper layer) and **shadows the shipped, tuned core of the same name**. Info-file updates are harmless; swapping cores is his call.

Worth a receipt on the GitHub listing — ROCKNIX/dArkOS/ArkOS all still ship this broken.
See [[ragnarok-os-fixes-applied]], [[ragnarok-audit-method]].
