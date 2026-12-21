---
name: ragnarok-maskrom-unbrickable-recovery
description: "The device CANNOT be truly bricked: Rockchip Maskrom Mode is a factory recovery gate etched in silicon. If the BootROM finds no valid idbloader at sector 64 (or you short the eMMC clock/data line to ground at power-on), it drops into USB-OTG recovery and waits for rkdeveloptool/upgrade_tool. This is why the 8/2-3 brick was recoverable, and we already ship the recovery blobs."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T15:27:13.860Z
---

# 🛟 MASKROM MODE — the device can't be truly bricked (Rockchip recovery gate)

The Rockchip **BootROM is immutable Mask ROM** (hard-wired transistors, 16-32KB, no flash/write lines — can't be changed). Its recovery behavior is the un-brickable safety net:

## The boot pipeline (why our split is per-chip)
`[POWER ON] → BootROM (Stage 0, immutable) → probes sector 64 (0x8000) → idbloader.img (Stage 1: SPL + closed DDR-init blob, wakes RAM) → U-Boot (Stage 2, open-source, our control) → Linux kernel → EmulationStation`
- The **DDR-init blob is chip-specific** (RK3326 ≠ RK3562) — this is the hard wall behind "one card = one chip's blob." Our overrides live in Stage 1 (idbloader per chip) + Stage 2 (U-Boot) — never the BootROM. [[ragnarok-subdevices-multichip]]

## Maskrom Mode = recovery (can't be erased)
If the BootROM finds **no valid idbloader signature** at sector 64 on eMMC AND SD (or you physically **short the eMMC clock/data line to ground while pressing power** — blinds the chip so it skips the dead OS), it runs its built-in **USB-OTG recovery loop** and waits for a host PC to flash it with **`rkdeveloptool`** or Rockchip **`upgrade_tool`**. This gate is etched in silicon — no OS corruption can remove it. **So no flash can permanently brick the device.**

## We already ship the recovery blobs
`/usr/share/bootloader/chargefix/`: **`MiniLoaderAll.bin`** (the Maskrom loader), **`bootloader_area.STOCK-920MHz.img`**, **`rocknix-uboot-REVERT.img`**. These are what you push over USB in Maskrom to restore boot. This is exactly how the **8/2-3 brick got recovered** ([[ragnarok-0803-brick-recovery-state]]) — re-flashed the eMMC after writing 4266 killed it.

## Practical
- Recovery = plug device to PC via USB-C (OTG/host port), force Maskrom (bad idbloader or short the clock pin), run `rkdeveloptool` / `upgrade_tool` with MiniLoaderAll.bin + the image.
- ⚠️ eMMC still hosts charging on its bootloader — NEVER blanket-wipe eMMC ([[ragnarok-emmc-never-wipe]]); Maskrom recovery writes specific blobs, not a full wipe.
