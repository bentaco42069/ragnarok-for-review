---
name: diagnose-his-system
description: Structured diagnostic protocol for Cole's Ragnarok handheld (ROCKNIX on the RK3562 RG43V). Trigger when something on the device misbehaves -- boot, charging, wifi, controls, audio, display -- to diagnose methodically from real evidence instead of guessing.
---

# Diagnose his system

Cole's project is not web apps or "features" — it's an embedded handheld (AISLPC RG43V Pro,
RK3562 SoC, ROCKNIX/Ragnarök OS): boot chains, u-boot, device trees, kernels, SD cards, PMIC,
WiFi/BT/charging. The downloaded coding plugins (feature-dev, code-modernization,
frontend-design, mcp-server-dev...) are built for mainstream software and mostly do NOT fit
this. This skill is the method for diagnosing HIS system: **evidence first, guess never.**
Pairs with [[stop-guessing]], [[actually-look-at-the-data]], [[NEVER-GUESS-verify-or-dont]].

## Step 0 — get the symptom verbatim; don't invent it
Confirm exactly what he saw and **how far it got**. Do NOT add details he didn't say (charger,
which device, which card). The STAGE it died at points straight at the cause:
- **Black screen, no logo** → DDR / idbloader / u-boot (before the kernel).
- **Boot splash then freeze** → kernel loaded fine; it's dying in init / mounting /storage / a service.
- **Carousel then crash** → EmulationStation / userspace.
- **Reboot loop or vibrate** → power/PMIC, or a device-specific DTB problem (e.g. wrong DTB for the board).

## Step 1 — know the boot chain (the stage tells you where to look)
BootROM → **eMMC idbloader runs FIRST (trains DDR + handles charging)** → u-boot → `extlinux`
on the SD boot (FAT) partition → KERNEL + selected DTB → splash → mount /storage → EmulationStation.
- **The eMMC boots before the SD.** The SD's DDR blob and charge u-boot sit **dormant** while the
  eMMC is present — that's why 4266 RAM and the charge-fix "don't take" unless the eMMC is handled.

## Step 2 — card is in the PC? Read the REAL card (facts, not the label)
- Identify which physical card by **SIZE** (256 original ≈ 238GB, 476 recon, Mini). Both boot
  partitions are labeled RAGNAROK and mount as E: — never tell them apart by letter/label.
- `fsutil dirty query <vol>` on each FAT/exFAT partition → did a yank leave it dirty?
- Boot (FAT) partition: read `extlinux/extlinux.conf` (which DTB it boots); confirm KERNEL and
  SYSTEM are present and non-zero; verify them against KERNEL.md5 / SYSTEM.md5.
- The ext4 partition Windows can't read → WSL loop-mount + `fsck.ext4 -n` (read-only) to see
  corruption. Raw physical-disk access / `wsl --mount` needs elevation — **ask first**.
- `device_trees/`: the DTB named in extlinux is present, non-zero, and decompiles clean (`dtc`).

## Step 3 — device is powered? Get the log, don't theorize
- SSH (root@<ip>, pw `[REMOVED]`): `[REMOVED]`, `journalctl -b`, `systemd-analyze blame` /
  `critical-chain`, `mount`, `df -h`.
- Pre-userspace hang (black/splash) → **serial console ttyS2 @ 1500000** (it's in the extlinux
  APPEND line) shows u-boot + early kernel where dmesg can't reach.
- busybox quirks on-device: `pgrep -x` lies (use `pgrep name`); avoid parens in remote sh.

## Step 4 — FACT vs THEORY, prove before touching
State the actual value next to the expected one. Do NOT declare a cause until a fact proves it.
Fix ONLY the proven cause. Back up the file/region first. **SD = re-flashable (low risk); eMMC =
brick zone, never blind-write.**

## The one-line test
Before saying why it's broken: **do I have a fact from THIS card / THIS device that proves it —
or am I guessing from the symptom?** If no fact: go get one (Step 2/3), or say I don't have it yet.
