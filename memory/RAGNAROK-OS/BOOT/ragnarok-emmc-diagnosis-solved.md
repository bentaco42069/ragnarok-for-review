---
name: ragnarok-emmc-diagnosis-solved
description: "8/6 DIAGNOSED ON LIVE HARDWARE: why EmuELEC 4.7 'won't clear' on the eMMC. boot-partition theory REFUTED (boot0 EMPTY). eMMC = pristine stock 4.7; the installer already has a 7/27 GPT fix, so his 'won't clear' predates it -> just needs a verified run. Cole's #1 goal."
metadata: 
  node_type: memory
  type: project
  originSessionId: fa5e0c84-676c-4181-8487-8cb72c2210c5
  modified: 2026-08-06T07:31:59.750Z
---

# 🔴🔓 eMMC / KILLING 4.7 — DIAGNOSED on the LIVE DEVICE (2026-08-06, read-only SSH to .54)

Cole's **#1 goal**: get EmuELEC 4.7 OFF the eMMC, Ragnarok ON it. Was "UNSOLVED / what survives is unexplained" in [[ragnarok-emmc-never-wipe]]. NOW diagnosed with hard evidence off the real device — not theory.

## GROUND TRUTH (read-only, real hardware)
- **Device boots Ragnarok from the SD** — `mmcblk1p1` (label RAGNAROK) = /flash; `mmcblk1p2` = /storage. The eMMC is NOT in the boot path right now.
- **eMMC (`mmcblk0`, 3.7 GB) = 100% PRISTINE STOCK EmuELEC 4.7.** GPT, 6 partitions: p1 `uboot`, p2 `trust`, **p3 `emuelec` (fat32, BOOTABLE `legacy_boot` — the whole 4.7: KERNEL/SYSTEM/extlinux/DTBs for board `ro520c`)**, p4 `swap`, p5 `STORAGE`, p6 `eeroms`. Stock Rockchip loader (`RKNS`) still at sector 64. **Nothing of ours is on it.**
- **🔴 BOOT-PARTITION THEORY REFUTED:** `/dev/mmcblk0boot0` AND `boot1` are **EMPTY (all zeros)**, 4MB each, force_ro=1. 4.7 is NOT hiding in the hw boot partition. (Kills the mmcblk0boot0 hypothesis from the 8/5 open items.)

## THE INSTALLER (found + fully read): `/usr/config/modules/MOD_TOOLS/*Install*EMMC*.sh`
Front-of-disk clone: `dd if=/dev/mmcblk1 of=/dev/mmcblk0 count=<P1_END MB>` (sector0 MBR + idbloader@64 + uboot@16384 + RAGNAROK p1) -> zeros the tail backup-GPT -> randomizes MBR id + FAT UUID -> zeros MBR entries 2-4 -> `parted mkpart` new STORAGE p2 + mkfs.ext4 -> rewrites extlinux UUIDs -> copies `/storage/.config` + connman WiFi -> **byte-verifies SYSTEM/KERNEL/dtb vs /flash, and ONLY THEN deletes Ragnarok from the SD.** Safety guard refuses to write the booted disk. (`installtointernal` also present.)
- **🔑 It ALREADY contains a `2026-07-27 GPT-HYBRID FIX`** whose comment is Cole's exact pain, verbatim: *"self-contradicting MBR-front/GPT-back hybrid and boots wrong -- the 'install didn't stay / had to wipe it 7 times' failure."* -> it zeros the stale backup GPT. **So Cole's "won't clear" was the PRE-7/27 behavior.**

## LIKELY RESOLUTION (needs Cole's explicit GO — it's an eMMC WRITE)
eMMC being untouched stock => the FIXED installer has NOT completed on this unit. So: **run the current installer + VERIFY.** Plan: Cole runs "Install Ragnarok Over EMMC" from Tools (GUI confirm works there) while Claude watches the eMMC live over SSH, THEN Claude re-reads the eMMC to CONFIRM `emuelec`/4.7 is gone + our loader present (verify, never assume). SD stays safe (self-delete only on perfect verify); device still boots SD if it fails; MASKROM + RKDevTool is the backstop -> [[ragnarok-maskrom-unbrickable-recovery]].
- ⚠️ residual risk to WATCH during the run: if the clone doesn't fully zero the PRIMARY GPT (LBA 1-33) because the SD's LBA 1-33 aren't zero, add an explicit `dd if=/dev/zero of=/dev/mmcblk0 bs=512 seek=1 count=33` before the clone. Confirm the GPT is gone post-run.

## HOW to reach the device (from the new laptop)
`wsl -d Ubuntu-24.04 -u root -- ... sshpass -p ragnarok ssh -o StrictHostKeyChecking=no root@192.168.68.54 bash -s < <script>`. Device was ON 8/6 ~03:15. Read-only diag scripts saved in the session scratchpad: emmc-diag.sh, emmc-diag2.sh, emmc-find-installer.sh, emmc-read-installer.sh. -> [[ragnarok-device-ssh]] [[ragnarok-newpc-wsl-setup]]
