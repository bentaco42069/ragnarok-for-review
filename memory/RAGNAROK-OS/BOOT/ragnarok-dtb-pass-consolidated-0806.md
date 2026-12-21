---
name: ragnarok-dtb-pass-consolidated-0806
description: "8/6 the ONE consolidated RG43V kernel-DTB pass — every DTB change batched so it's one edit+build+flash, not many. Anchored by the CONFIRMED Type-C/husb311 finding (RG43V HAS the chip). Lists each item + exact node + status. Separates true kernel-DTB items from the DDR-bin / u-boot-firmware / bootloader passes. Multi-device: lands per-board via DTB selector; clocks stay per-chip."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-09T14:55:57.547Z
---

# 🌳 RG43V KERNEL-DTB PASS — consolidated so ALL of it lands at once (2026-08-06)
Cole: "get everything DTB-related ready so it can all be dealt with at once… one at a time, all of it." Nodes verified in the decompiled `rk3562-rg43v.dts` (from `E:\Files\Ragnarok-CardUpdate\device_trees\rk3562-rg43v.dtb`). Supersedes the BUILD-2 list in [[ragnarok-dtb-pass-tested-targets]] with exact confirmed targets.

## BATCH — one kernel-DTB build (rk3562-rg43v.dts + rk3562-darkos.dtsi override)
1. 🔌 **USB-host / Type-C (THE big one)** — add `husb311@4e` node + enable `i2c@ffa10000` + `usb-role-switch` + `rockchip,vbus-always-on` + `usb-c-connector` + RK817 charger extcon → TCPC. Copy from `rk3562-rg52mini.dts` (or the RG43V's own stock DTB — same wiring). **Unlocks BT-dongle hosting AND charge-while-hosting on the powered Y-splitter.** CHIP CONFIRMED PRESENT -> [[ragnarok-rg52mini-bt-charge-3pieces]]. Currently RG43V has only `dr_mode="otg"` (line 973).
2. 🎮 **GPU 1100** — add `opp-1100000000` @1.100V to gpu-opp-table (tops at `opp-1000000000` now, line 2112). vdd_gpu max 1.1V confirmed [[ragnarok-never-substitute-his-numbers]].
3. ⚡ **CPU 2496 (DTB half)** — cpu OPP has only `opp-2016000000` (line 366); add `opp-2496000000`, KEEP 2016. ⚠️ the real gate is BL31 firmware (u-boot FIT ATF) — that's the SEPARATE u-boot patch, not this DTB.
4. 🔋 **Charge current — DONE 8/9: raised 2500→3000mA** in shared `rk3562-rg43h.dts` (V+H same board, V inherits). Safe: ~0.75C@4000 / ~1C@factory-2906; PMIC+cell copper-heatsinked. ⚠️ **CORRECTION of the old "→3.5A" note (bad-info Cole caught 8/9):** 3500 is the rk817 chip HARD-MAX (driver `rk817_charger.c` rejects >3500), NOT a safe target; the actual DTS source note says push "toward 2900 (1C)". **Input already MAXED at 3000** (driver input ceiling = 3000mA; CANNOT go higher). 3500 charge only if the V's physical pack is confirmed ≥4000mAh. 5A NOT possible (HW). Factory RG43V DTB = 2906mAh/1500mA; source overrides to 4000 (H's real label).
5. 🕹️ **Analog joystick inversion** — `play_joystick` node (line 6216, `joysticks_numbers=2`); fix inverted X/Y (up=down) via axis sign/min-max [[custom-os-build-plan]].
6. 📳 **Rumble** — `moto_gpio` node present (lines 1830/6955). ⏳ NEEDS Cole's quick HW test first (does rumble fire?) — then fix if dead.
7. 🎧 **Headphone jack** — `hp-det`/`hp-con` nodes (5827+) + rk817 codec. ⏳ NEEDS Cole's HW test (does the jack auto-switch?) — then fix hp-det/extcon.
8. 📶 **Internal BT (RK915)** — `wireless-bluetooth` node = `status="disabled"` (line 6202). DECISION not test: enable vs stay dongle-only (driver init was iffy on HW).
9. 💥 **Random hard reset** — OPEN; read `/storage/reset-recorder.log` on the handheld NEXT device session. Prime suspect = USB host-controller flapping ~5s → item #1 likely FIXES it.
10. 🔌 **`rockchip,wakeup-config=<0x10>`** (darkos.dtsi:297) — review re: plug-in-auto-boot (mostly bootloader, verify).

## SEPARATE passes (NOT kernel DTB — don't lump)
- **DDR 4266** = ✅ CONFIRMED + WIRED, not "maybe." RAM is **Samsung K4U8E304FE-EGCE LPDDR4X, RATED 4266 MT/s** (manufacturer datasheet — Cole found it online; the RAM IS spec'd for it). The **4266 blob `rk3562_ddr_2133MHz_eyescan.bin` (2133MHz=4266MT/s) IS wired** in `u-boot-RK3562/package.mk` (replaces stock 920) + slider ceiling 4266. ⏳ ONLY open = capture the clean training log on-device (serial ttyS2@1500000) to prove the PHY locks it = a signal-tuning question, NOT RAM-capability. ⛔ Do NOT re-raise a "1392MHz PHY cap" — Cole killed that theory. The 8/3 "fail" was CONFOUNDED (wrong loader bricked eMMC) [[ragnarok-0803-brick-recovery-state]] [[rg43v-ddr-speed]].
- **CPU 2496 BL31** = u-boot FIT ATF firmware patch (rag-fix-cpu-2496 / rag-crack-2496 + maxflag; both FIT copies 0x148e24/0x348e24, recompute atf-1 sha256) [[ragnarok-never-substitute-his-numbers]].
- **Charge-while-off / boot-charger freeze / auto-power-on / red LED** = u-boot bootloader (`not-save-power-en`) [[ragnarok-charger-boot-freeze-answer]] [[ragnarok-drain-anim-uboot-cluster]].

## MULTI-DEVICE (Cole: "usable everywhere on all devices in the DTB selector") — ⚠️ GAP FOUND 8/6
⚠️ **The OC (CPU 2496/2592, GPU 1100) is ONLY in `rk3562-rg43v-v1.dts` — NOT in `darkos.dtsi`, NOT in rg43h/rg52mini DTS** (verified: rg43v-v1 has all three OPPs; rg43h/rg43h-v1/rg52mini/rg52mini-v1 have ZERO; darkos.dtsi has the vdd_gpu 1.1V rail but NOT the OPP entries). So on RG43H / RG52 Mini the OS runs STOCK clocks. And the SLIDER ceilings (2592/1100) ARE shared RK356X-wide (ES patch `0100-ragnarok-menu-bg`), so those boards offer a 2592 slider with no matching OPP → clamp/fail.
- ✅ **FIXED 8/6 — OC UNIVERSALIZED (compile-verified):** byte-copied the full OC ladder (CPU 2040-2592 incl 2496/2592, GPU 925-1100 incl 1100, + `&cpu0..3 { clocks=<&cru ARMCLK> }`) from `rk3562-rg43v-v1.dts` into the SHARED **`rk3562-darkos.dtsi`** (appended under marker "RAGNAROK UNIVERSAL OC"; backup `rk3562-darkos.dtsi.bak-pre-oc`). rg43h + rg52mini (+v1) `#include` darkos → now inherit it. **Compile-VERIFIED:** cpp+dtc of rk3562-rg43h / rk3562-rg52mini / rk3562-rg43v-v1 all build clean, opps 3/3 (2496/2592/1100). rg43v-v1 untouched (kept own copy). Kernel PLL rates for these come from `0100-ragnarok-kernel-cpu-armclk-2496.patch` (common to all RK356X, already wired). On-device proof = next flash (Cole's GO). darkos.dtsi is ROCKNIX device SOURCE (survives clean build).
- DTB selector itself = OK (all boards + v1 variants present). Type-C block = per-board where husb311 physically exists (RG43V ✓, Mini ✓, RG43H = no husb311 node in its stock).
- ⛔ CLOCKS ARE PER-CHIP — RK3562 numbers NEVER cross to RK3326 (R40XX/R36 = SEPARATE family, own DTS, correctly does NOT inherit) [[ragnarok-multidevice-plan]].

## ✅ PERF/CLOCK RE-AUDIT VERIFIED (8/6, from build tree)
- CPU: **2496** (2.5GHz Valkyries, 24×104) + **2592** (100% Rage ceiling, 24×108) BOTH wired — kernel PLL patch `0100-ragnarok-kernel-cpu-armclk-2496.patch` + DTS OPP (`rk3562-rg43v-v1.dts` opp-2496/2592/2448); sub-bus dividers pinned. 2592 = intentional Rage ceiling, NOT a bug.
- GPU: **opp-1100000000** present in the shipped v1 DTB + vdd_gpu rail 1.100V + slider max 1100. ✅
- ZRAM 3584 (3.5G); governors ondemand(menu)/performance(in-game) per-tier — wired. Ceilings in survive-flash patchers (0100-ragnarok-menu-bg / 0102-ragnarok-rage-window).
- ⚠️ **SHIPPED default DTB = `rk3562-rg43v-v1`** (config.xml fdt), NOT plain `rg43v` — target v1 for the Type-C add + confirm v1's husb311 absence.
- On-HW UNTESTED: actual clock-to-2592 + DDR-4266 training-lock (needs device + serial ttyS2@1500000).

⚠️ Build+flash = Cole's GO. This is the ASSEMBLED plan, not executed.
