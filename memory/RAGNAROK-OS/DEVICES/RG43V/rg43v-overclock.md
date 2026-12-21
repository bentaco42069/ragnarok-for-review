---
name: rg43v-overclock
description: "RG43V overclock TRUE CEILINGS (7/20 re-derived). Every 'ceiling' in the old body below was BEATEN: CPU 2016â†’2496 (our armclk patch), GPU 1000â†’1100, RAM 3120 is firmware-walled not chip-walled (chip=4266). Silicon ceilings need TESTING on a booting device."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-07-25T08:24:57.246Z
---

# âš ï¸ 2026-07-20 â€” EVERY "DEFINITIVE CEILING" IN THE OLD BODY BELOW WAS WRONG. Re-derived from real source.

He caught me: I called ceilings "closed/definitive" and each was later beaten. **Trust his decisions, not my old conclusions.** Heat is NOT a constraint â€” he heat-sinked everything; push on voltage + silicon only. **We own the kernel tree**, so CPU/GPU limits are silicon (extendable by us), NOT the enumerated tables.

## The REAL ceiling picture (from bmdhacks/kernel_rk3562 source + rkbin, verified 7/20)
- **CPU â€” was "2016 CLOSED", actually 2496 and extendable.** `projects/ROCKNIX/packages/linux/patches/RK356X/0100-ragnarok-kernel-cpu-armclk-2496.patch` adds `RK3036_PLL_RATE(2496000000,1,104,1,1,1,0)` and registers a kernel `armclk` off APLL (re-parents core off `scmi_clk_cpu` â†’ escapes BL31's 2016 cap). All 5 PLLs (apll/gpll/cpll/dpll/npll) are `pll_rk3328` sharing `rk3562_pll_rates` â€” **we add rows to push higher** (2592/2688/2784 = clean 24MHzÃ—fbdiv). Limit = APLL VCO (~3GHz) then A53 silicon (rated 2.0GHz). True max = TEST.
- **GPU â€” was "1000 max", actually 1100; wall is VOLTAGE not clock.** `clk_gpu_pre` = COMPOSITE off `gpll_cpll_p` (4-bit div) â†’ clock can reach ~2496. Real wall: `vdd_gpu` regulator-max = **1100000 ÂµV (1.1V)** in `rk3562-darkos.dtsi`; 1100MHz already eats it. Push = raise that cap in our tree + add opps + test. pwm7 regulator.
- **RAM â€” ðŸ”´ SUPERSEDED 2026-07-21. RAM MAX = 4266 MT/s (4266 MT/s), NOT 3120.** Everything below about "3120 is the ceiling / nothing above 1560 has firmware" was BEATEN by building `his 4266 eyescan DDR blob` from Rockchip's real LP4X eyescan firmware (in `devices/RK356X/packages/u-boot-RK3562/prebuilt/`, with a 2000MHz eyescan fallback). **NEVER call 3120 the RAM ceiling again â€” it is 4266.** ([[ragnarok-max-clocks-2592-4266]]) [Historical note kept: chip=Samsung LPDDR4X 4266-rated; the old 1560/3120 blob was the pre-eyescan attempt.]

## THE GATE
Silicon ceilings for CPU/GPU can only be found by **stress-testing a BOOTING device**. It won't boot until RAM trains. So: land the RAM boot first, THEN walk CPU/GPU up their ladders. Serial (`ttyS2@1500000`) makes each test fast. See [[ragnarok-never-substitute-his-numbers]], [[ragnarok-cpu-2496-kernel-armclk]].

---
# ðŸ—‘ï¸ OLD BODY BELOW IS SUPERSEDED â€” kept only to remember what NOT to trust
# THE CPU QUESTION IS CLOSED â€” 2016 IS THE CEILING. Do not reopen it.

Proven three independent ways on 2026-07-16. **2016 MHz is simultaneously stock AND the maximum.** There is no locked headroom.

1. **The firmware rate table.** `rkbin/bin/rk35/rk3562_bl31_v1.22.elf` holds the CPU rate table at **0x28024**: 12-byte entries `{rate, f1, f2}` descending â€” 2016, 1896, 1800, 1704, 1608, 1416, 1200, 1008, 816, 600, 408, then zeros. **2112/2208/2304/2400/2500 appear NOWHERE in the blob.** His chargefix uboot.img carries the same table (1608 x6, 1800 x4, 1896 x4, 2016 x2).
2. **The kernel cannot reach the clock.** `clk-rk3562.c` has **ZERO** armclk/cpuclk references. PD_CORE's dividers are `CLK_DIVIDER_READ_ONLY` and their parent is **`scmi_clk_cpu`** (firmware). The cpu node is `clocks = <&scmi_clk 8>`. `CONFIG_CPUFREQ_DT=y` + `ARM_SCMI_CPUFREQ` unset â†’ cpufreq-dt calls clk_set_rate on the SCMI clock â†’ ATF validates â†’ **-22 EINVAL**.
3. **The newest upstream driver agrees.** The barebox RK3562 clk patch ALSO leaves the core clock to SCMI, read-only. **No public source anywhere publishes the RK3562 core mux/div registers.** Building an armclk means inventing hardware addresses â†’ a wrong guess sends the CPU clock somewhere random = MASKROM recovery.
4. **Rockchip rates the RK3562 at 2.0GHz.** The "2.5GHz" this project was built around was never real.

**And patching ATF is a trap**: `u-boot-RK3562/package.mk` has `PKG_URL=""` and just `dd`s his prebuilt `chargefix-uboot.img`. The BL31 that runs comes from **his charge-while-off bootloader** â€” patching it risks his #1 feature for rates that don't exist in any table.

Matches the 7/12 hardware test: probed 2112â€“2500, **all** fell back to 2016 with -22.

# GPU: 1000 IS REAL â€” and it was being left on the table

- The **firmware HAS a 1000MHz GPU entry at 0x28120** (a second table; the first tops at 900).
- **1000MHz was verified reached on his hardware 7/12 @ 1.075V.**
- But the **stock `gpu_opp_table` in `rk3562.dtsi` stops at 900**, so the rung was never selectable. `vdd_gpu` allows up to **1.1V** (regulator-max-microvolt = 1100000); stock 900 sits at 1.0V.
- **FIXED 2026-07-16**: appended `&gpu_opp_table { opp-1000000000 { ... } }` to `projects/ROCKNIX/devices/RK356X/linux/dts/rockchip/rk3562-rg43v-v1.dts` â€” `opp-supported-hw = <0xf9 0xffff>`, microvolt 1075000 (max field 1100000), L0â€“L4 spread mirroring the 900 entry +75mV.
- Performance Manager: **GPU safe 900 â†’ max 1000 = REAL headroom** (this is the only genuine OC on this device).

# RAM: locked at maximum, cannot scale
`dmc-opp-table` in the shipping DTB has **one distinct frequency: 1560 MHz = 3120 MT/s**. It is permanently maxed. A RAM slider is a lie â€” it is now a **readout** in the Performance Manager. Highest DDR blob in rkbin is `rk3562_ddr_1560MHz` â€” 3120 IS the ceiling.

# Honest slider caps (shipped)
CPU **1200â€“2016** (safe==max, gate can never fire) Â· GPU **300â€“1000**, safe **900** Â· RAM **readout 3120** Â· ZRAM **0â€“3584** (real, software).

**Old revert path** (if an OC DTB was ever hand-installed on-device): `cp /flash/device_trees/rk3562-rg43v-v1.dtb.orig.bentaco /flash/device_trees/rk3562-rg43v-v1.dtb`.
Governor/idle notes + `bentaco-controls.sh` history: see [[rg43v-controls-fix]]. Do NOT `systemctl reboot` on RK3562 (hangs).
See [[ragnarok-os-fixes-applied]], [[custom-os-build-plan]].
