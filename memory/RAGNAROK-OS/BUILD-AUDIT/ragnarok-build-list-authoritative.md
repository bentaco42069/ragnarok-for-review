---
name: ragnarok-build-list-authoritative
description: "THE authoritative 58-item build list for Bentaco's Ragnarok BT OS — read this BEFORE any build; do not summarize from memory"
metadata:
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

**READ THIS FILE BEFORE BUILDING. Do NOT rebuild the list from memory/summary — that is exactly how it got botched.**
Verified against BUILD-master-bug-fix-list.md + all memories on 7/14/2026, with Bentaco.

## A. BOOT / eMMC
1. eMMC cardless boot — installer must write bootloader for **RK356X** (his chip), NOT gated to RK3326
2. Install-to-eMMC must **COPY `/storage/.config` + `/storage/.cache/connman`** (not wipe tuning+wifi)
3. `systemctl reboot` HANGS on RK3562 → clean-poweroff path only
4. Install order: RKDevTool stock FIRST, then install-to-eMMC

## B. POWER / PERFORMANCE
5. Shutdown reboots instead of powering off → RK817 PMIC power-off register poke (i2c)
6. **Governor + ZRAM MUST PERSIST across reboot** (perf-persist service, runs late, 5x verify-retry)
7. **TWO-TIER, HOOK-DRIVEN — ⛔ NOT schedutil** (he caught schedutil ramping too soft — Crazy Taxi sluggish):
   - Idle (ES menu / paused / not playing) → LOW cool governor (powersave or capped ondemand)
   - **Game launch → per-emulator hook SNAPS all cores to `performance`, INSTANT, zero ramp**
   - Reverts to idle-low on exit
8. **All 4 cores forced ONLINE**
9. **CPU OC:** stock 2016 is **SCMI-FIRMWARE-GATED** (clk_set_rate → -22). DTB OPPs alone are NOT enough.
   BUILD TASK: patch **TF-A / rkbin BL31 rate table**. Target **~2300–2350** (2496 = 104x24 if it unlocks).
   May be a sealed blob → be honest if 2016 is the hard ceiling.
10. **GPU OC → 1000–1100MHz** (1000@1.075V verified on device; vdd_gpu max = 1.1V)
11. **RAM = Samsung LPDDR4X (K4U8E304FE),