---
name: ragnarok-emulation-preflight
description: "Bentaco's ask: dress-rehearse the built image in ARM emulation on the PC BEFORE it touches his device. How to do it, what it can/can't catch, and the gotchas."
metadata: 
  node_type: memory
  type: project
  originSessionId: 7ebf0232-640f-49ba-b4aa-b3537f9c3957
---

# 🧪 EMULATION DRESS-REHEARSAL — test the image before his hardware (his 2026-07-18 ask)

He wants: "create a mockup of the SD card, install the disk image, run it in Ubuntu, fix anything BEFORE I put it in my machine." **Do this as a GATE before every card delivery.**

## What it CAN catch (the software layer = where my changes live)
- ES binary + all shared libs resolve under ARM emulation (would it even launch).
- Theme installed, complete, valid XML, the right subset present, fallback theme present.
- Config files parse (es_settings.cfg etc.).
- **Boot/autostart scripts + migrations run correctly** (hostname purge, wifi enable, theme switch) — this is where it earned its keep.

## What it CANNOT catch (needs his real device)
- ES actually RENDERING the theme — ES needs a GPU/GL context; offscreen SDL just hangs at init, no es_log. Theme *look* = his device only.
- The Rockchip u-boot, Mali GPU, the physical panel, charging — hardware-specific, and my changes don't touch them.

## The method (all in ONE root wsl call — WSL does NOT persist mounts across `wsl bash -c` calls)
1. `apt-get install -y qemu-user-static binfmt-support` → registers aarch64 binfmt with the **F (preload) flag**, so you can chroot a RO squashfs directly (qemu need not be copied in).
2. `gunzip -c <img>.gz > mock-sd.img` (the "mock SD"); `losetup -fP --show mock-sd.img` → `/dev/loopNpX` (p1=RAGNAROK boot vfat, p2=STORAGE ext4).
3. `mount loopNp1 /mnt/mb; mount -o ro /mnt/mb/SYSTEM /mnt/mr` (SYSTEM is the squashfs on the boot partition).
4. bind `/proc /sys /dev /dev/pts` into /mnt/mr; bind a WRITABLE dir over `/mnt/mr/storage` (simulate /storage); **`mount -t tmpfs tmpfs /mnt/mr/tmp`** (CRITICAL — see gotcha).
5. `chroot /mnt/mr /bin/bash -c '...'` runs aarch64 via binfmt.
6. Autostart scripts live at **`/usr/lib/autostart/common/`** (not /usr/config/autostart).

## ⚠️ GOTCHAS (cost me an hour of false "hangs")
- **`/tmp` MUST be a writable tmpfs in the chroot.** `set_setting`→`del_setting`→**`wait_lock`** (in `/etc/profile.d/001-functions`) creates `/tmp/.system.cfg.lock` with `set -o noclobber`. On the RO squashfs /tmp the write fails → `while true; do sleep 1; done` → **infinite hang that looks like a script bug but is the RO /tmp.** With a tmpfs /tmp it runs EXIT=0.
- **`. /etc/profile` in the chroot hangs** on its own profile.d wait-loop / heavy setup — which is how I found a REAL bug: **autostart scripts must source `. /etc/profile.d/001-functions` (just the functions), NOT the full `. /etc/profile`** — that's what every stock autostart does (001-setup/003-logging/008-perfmode). My 002/003 wrongly sourced full /etc/profile; fixed (commit after c718548).
- ES writes its real log to `~/.emulationstation/es_log.txt` (HOME=/storage) not stdout; but offscreen ES never gets far enough to write it (GL init).
- Each `wsl bash -c` is a fresh mount namespace — do setup+test+cleanup in ONE script, and remember the losetup persists but the mounts don't.

## Result of the first rehearsal (20260718 ARTFLIX build)
Caught the /etc/profile-source bug; confirmed 002 (aurknix→Ragnarok-BT-OS + wifi on) and 003 (theme→artflix) run EXIT=0 with device-like /tmp; ES libs + ARTFLIX theme valid. No blocking bugs → cleared for card. → [[ragnarok-theme-artflix]] [[ragnarok-preflight-script]]
