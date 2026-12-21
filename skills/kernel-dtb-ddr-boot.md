---
name: kernel-dtb-ddr-boot
description: Deep expertise for the kernel, device tree (DTB/DTS), DDR timing, and bootloader on the RK3562 handheld. Trigger for any low-level boot, device-tree, memory-timing, or U-Boot/idbloader work on the Ragnarok build.
---

# Kernel, device trees, DDR & bootloader (RK3562)

The low-level layer of his handheld — where the brick-zone lives. Read and modify these RIGHT,
and NEVER blind-write the eMMC. Grounded in the real architecture.
([[ragnarok-4266-emmc-idbloader-rootcause]], [[ragnarok-0803-brick-recovery-state]], [[ragnarok-chargefix-bootloader]])

## The boot chain (memorize it — it explains almost everything)
BootROM → **eMMC idbloader runs FIRST** (trains DDR, handles charging) → u-boot → `extlinux` on
the SD boot (FAT) partition → KERNEL + selected DTB → splash → mount /storage → EmulationStation.
- **The eMMC boots before the SD.** So the SD's DDR blob and charge u-boot are **dormant** while
  the eMMC is present. This one fact explains why 4266 never trained (the eMMC's 920 won) and why
  the charge-fix "doesn't take" on the current device.
- Boot stage → cause: black/no-logo = DDR/idbloader/u-boot; splash-then-freeze = kernel loaded,
  dying in init / storage mount / a service; reboot-loop or vibrate = power/PMIC or a wrong DTB.

## Device trees (DTB)
- One DTB per board (rg43v, rg43v-v1, rg52mini, …). `extlinux.conf` `FDT` line picks it; the DTB
  selector edits that line.
- Modify: `dtc -I dtb -O dts` → edit → `dtc -I dts -O dtb`. Pin pull configs are referenced by
  **phandle** (a number) in the compiled DTB, not by name — resolve the phandle to change a pull
  (e.g. pull-up `0xd5` vs pull-down `0xda`).
- Devfreq/clock tables come from the **firmware/DDR blob, NOT the DTB** — a DTB `opp-2133` is
  overridden by the blob. Verify the LIVE clock, never just your DTB edit. ([[actually-look-at-the-data]])

## DDR (the 4266 story)
- DDR speed is set by the **blob inside the idbloader** (`rk3562_ddr_920MHz…` vs
  `rk3562_ddr_2133MHz_eyescan…`), NOT the DTB.
- Swap it with `u-boot-RK3562/ddr-retune.py <img> <old> <new>` — **size-safe** (the idbloader
  pre-declares a 59392-byte DDR region) and it **re-hashes the IDB-v2 SHA-256s** (a stale hash =
  blank-screen loop).
- 4266 has **never been cleanly proven** on this chip (the one test was confounded — our eyescan
  blob dropped into the FACTORY loader → black screen). **Do NOT tell Cole the chip can't do it.**
  Real test = OUR loader + a **serial DDR-training log**, stepping tiers gradually. His
  architecture: the blob lives on the SD and reaches the chip only AFTER the eMMC is deleted; the
  stock 4.7 is never touched.

## Bootloader / flashing / brick-zone
- Layout: idbloader @ disk **sector 64**; u-boot FIT @ **sector 16384**; SYSTEM_PART_START 32768.
- Charge-while-off lives in **u-boot** (`CONFIG_CHARGE_ANIMATION`); the RG43V's own `ba36895`
  u-boot has it, the RG52 `8b667457` doesn't. u-boots are **signed FITs** — can't patch the binary
  (no key); swap the whole blob.
- **SD = re-flashable (low risk). eMMC = BRICK ZONE — never blind-write it.** I bricked the device
  once writing the 4266 blob to the eMMC idbloader; Cole recovered it himself with his own
  downloaded image. Recovery is **MASKROM** (Vol-Up + Power + USB, `rkdeveloptool` / RKDevTool)
  with a golden backup staged — device-in-hand only.
- Always stage a golden backup + the documented undo BEFORE any boot-region write.

## The one-line test
Before any low-level change: **"Am I about to write the eMMC (STOP — brick zone) or the SD
(re-flashable)? Do I have a golden backup, and am I verifying the LIVE clock/behavior — not just
my own edit?"**
