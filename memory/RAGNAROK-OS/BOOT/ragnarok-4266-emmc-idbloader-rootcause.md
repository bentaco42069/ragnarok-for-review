---
name: ragnarok-4266-emmc-idbloader-rootcause
description: "WHY RAM ran 1840 not 4266 despite 4266 being built: the eMMC's factory 920 idbloader boots BEFORE the SD and trains the RAM; the SD already carries the 4266 blob but it's dormant. Fix staged (surgical eMMC DDR-blob swap, charging proven intact). Awaiting Cole's go for the eMMC write."
metadata: 
  node_type: memory
  type: project
  originSessionId: c35f90d8-62b9-4887-81bb-d9b7ff685524
  modified: 2026-08-05T10:10:13.364Z
---

> ⛔⛔ SUPERSEDED / DANGER (8/3, re-read raw log end-to-end): the eMMC write below WAS DONE and it
> **BLACK-SCREENED the device**. Cole **REFUSED my recovery files** and fixed it HIMSELF via the dev tool
> with a **NEW full eMMC image he downloaded** (NOT my 920 restore) — the SD OS survived 100% intact.
> **Do NOT blind-write the 4266 blob to the eMMC again.** The "awaiting go" framing is DEAD.
> - ⚠️ **My black screen was NOT proof the chip can't do 4266.** I dropped OUR eyescan blob (built for OUR
>   ROCKNIX loader) into the **FACTORY** loader → confounded test. In-log I admitted: *"I do NOT actually
>   have a clean test proving 4266 can't work."* 4266 = **never proven NOR disproven.** ❌ The "~1392 MHz
>   RK3562 cap" was MY theory; Cole rejects it (real 4266 spec found online). Cole's position: *"we have
>   already proven the chip does it."* Do NOT tell him the chip can't.
> - ✅ **THE ONLY ACCEPTABLE PATH (Cole's architecture, verbatim):** *"Get the Blob living on the SD card
>   OS like it's supposed to be, so then we can get it onto the chipset AFTER we delete emmc."* Blob lives
>   on the **SD OS** → reaches the chip only via the install flow **after the eMMC is deleted** → stock
>   **4.7 NEVER touched.** Table steps up **gradually in tiers** (the whole point). Prove it with **OUR
>   loader + a SERIAL DDR-training log**, golden restore staged — never a blind write. NEVER done yet.
> See [[ragnarok-0803-brick-recovery-state]]. CPU 2592 OPPs (SD DTB, runtime) are fine/live — never bricked.

## 🆕 8/5 GOOGLE ROUND-2 LEAD — invalidate the eMMC's sector-64 RKNS magic (4 bytes) → BootROM falls to the SD
The elegant path to "SD trains the RAM, 4.7 never runs" WITHOUT a full eMMC install: **zero the 4-byte `RKNS` magic at eMMC sector 64** (`dd if=/dev/zero of=/dev/mmcblk0 bs=1 seek=32768 count=4` — 32768 = sector64×512). BootROM sees an INVALID signature → **rejects the eMMC idbloader and falls to the SD** (mmcblk1), whose idbloader (our 4266 blob) then trains the RAM. Reversible (restore the 4 bytes), partitions/charging-uboot@16384 untouched.
- 🔑 **CRITICAL distinction from the 8/3 brick:** 8/3 wrote a VALID-signature-but-HANGING 4266 blob into the eMMC idbloader → it executed + hung during DDR training → NO fall-through (a valid-but-hanging loader isn't retried) → black screen. Q5 here is the OPPOSITE: an **INVALID signature = clean pre-execution rejection → fall-through to SD.** Different mechanism, likely why it could work where 8/3 didn't.
- ⚠️ UNVERIFIED on RK3562: does an invalid eMMC sig fall to SD, or to MASKROM? Needs a HW test. Safe-ish test on .54 (its eMMC+SD idbloaders are byte-IDENTICAL, so zeroing eMMC RKNS → SD's identical loader trains RAM → should boot the same; 4-byte golden backup + maskrom recovery staged). ⛔ eMMC write = Cole's EXPLICIT go only ([[ragnarok-0803-brick-recovery-state]]).
- Device-verified premises (read-only on .54): eMMC hardware boot partitions `mmcblk0boot0/1` EXIST but are EMPTY; eMMC UDA sector64 = RKNS = byte-identical to SD; mmc-utils NOT installed (build via `./scripts/build mmc-utils`, or read ECSD via debugfs `/sys/kernel/debug/mmc0/*/ext_csd`). Google says factory-stock also keeps the loader in the UDA (not boot0). ⚠️ **Google's Q3 "universal installer" script has a BUG — it zeroes sectors 32768→131072, but OUR RAGNAROK p1 FAT32 starts at 32768 → it would destroy our own boot partition. DO NOT run it.** [[ragnarok-emmc-never-wipe]] [[ragnarok-maskrom-unbrickable-recovery]] [[ragnarok-0805-open-items-and-docs]]

# 🔴 4266 ROOT CAUSE (2026-08-02, PROVEN on device .73) — the eMMC boots first

For weeks the RAM read **1840 MT/s (920 MHz)** on the handheld even though 4266 was
"built and baked." Cole was furious ("we tested it with the sliders repeatedly, it was
supposed to be ON the handheld"). He was RIGHT that it's built — I was wrong to ever say
"not built." Here is the actual, device-verified reason:

## The mechanism
- The device boots off the **SD (mmcblk1)** for kernel/rootfs, BUT the **RK3562 BootROM
  runs the eMMC (mmcblk0) idbloader FIRST**. DDR is trained in the first ~100ms by whichever
  idbloader the BootROM executes = **the eMMC's**.
- **eMMC (mmcblk0) idbloader = factory `rk3562_ddr_920MHz_v1.07.bin`** (byte-confirmed at
  RKNS 0x8000/0x88000, blob @ +0x800). It trains RAM at 920 and hands the kernel a
  **4-setpoint table 324/528/780/920** — exactly what live `dmc` devfreq shows.
- **SD (mmcblk1) idbloader ALREADY carries the 4266 blob** (`rk3562_ddr_2133MHz_eyescan.bin`,
  byte-confirmed) — but it's DORMANT: the eMMC already trained the bus before the SD is read.
- The loaded DTB (`rk3562-rg43v-v1.dtb`) dmc-opp-table HAS `opp-2133000000` +
  `opp-1560000000` (no opp-920!) — but devfreq `available_frequencies` come from the
  **firmware/blob table, NOT the DTB**, so the DTB's 2133 is overridden and never exposed.
  Proof it's the 920 blob training: live table is the 920 blob's native 4 setpoints; a 2133
  blob would advertise 6 (324/528/780/1056/1560/2133). See [[rg43v-ddr-speed]].

## Why the "4266 performance mode" seemed to work
The perf-mode tiers (CPU/GPU/ZRAM) DO work + were tested. The RAM slider showed/wrote
`ram.mts` but the number underneath was clamped to 920 by the eMMC the whole time. The old
"3120 MAXIMUM" readout was even a known lie ([[rg43v-ddr-speed]] history). Nobody caught
that the RAM trainer is the eMMC, not the SD — it only surfaces when you read the live DMC
clock on hardware, which Cole finally did.

## THE FIX (staged + verified 8/2, NOT yet written to eMMC)
Swap the DDR blob in the **eMMC** idbloader 920→2133 using
`devices/RK356X/packages/u-boot-RK3562/ddr-retune.py` (img old new). It is **size-safe**:
the idbloader pre-declares a 59392-byte DDR region, so both 920 (58064) and 2133-eyescan
(59208) drop in with NO layout change; it re-hashes the IDB-v2 SHA-256s (stale hash =
blank-screen loop — the whole point of the tool). Ran it on the eMMC's OWN 16MB dump →
`rc=0`, both copies swapped + rehashed + self-verified.
- **Charging PROVEN intact**: diff golden(920) vs patched(4266) = changes ONLY inside the
  two DDR-blob regions + their 4 hash slots (0x8090/0x8600 ×2). `0x100000..end` (u-boot /
  charging) **byte-identical: True**. eMMC never blanket-wiped ([[ragnarok-emmc-never-wipe]]).
- **Write bound (safe)**: eMMC p1 `uboot` starts sector **16384**; all changes are in
  sectors 64..1208. Write ONLY first **2048 sectors (1 MiB)** →
  `dd if=...4266-patched.bin of=/dev/mmcblk0 bs=512 count=2048 conv=notrunc; sync` — nowhere
  near uboot/trust/data.
- **Staged on PC**: `F:\Files\Ragnarok-DDR-4266-eMMC-fix\` =
  `emmc_bootloader_16M.GOLDEN-920-backup.bin` (exact restore) +
  `emmc_bootloader_16M.4266-patched.bin` (the 4266 version). Device dump md5 of golden =
  `54d4e85d...`, patched = `90e7637e...`.

## ⚠️ THE ONE HONEST RISK (why it needs Cole's careful go)
4266 has **never actually been allowed to train on this exact chip** (the eMMC 920 always
won). If the RK3562 PHY can't lock 2133 on this unit, the DDR init **hangs → black screen →
device won't boot**. There is **no SD fallback on a train-hang** (a valid-but-hanging
idbloader isn't retried). Recovery = **MASKROM** (force USB download, `rkdeveloptool` write
the golden backup) — device-in-hand + his kit. Recoverable, not a permanent brick, but
"device down until recovered." History: the untuned 1560 blob black-screened rather than
step down ([[rg43v-ddr-speed]]), so assume black-screen is possible; 2133 is eyescan-tuned
(better odds) but unproven. → do NOT blind-write; Cole says go + reboots + we read live
`cur_freq` (4266 = 2133000000 Hz). If black screen, restore golden via MASKROM.

Links: [[rg43v-ddr-speed]] [[ragnarok-emmc-never-wipe]] [[ragnarok-max-clocks-2592-4266]]
[[ragnarok-never-substitute-his-numbers]] [[ragnarok-idbloader-sector64]].
