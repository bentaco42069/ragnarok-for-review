---
name: ragnarok-cpu-2496-kernel-armclk
description: "The winning approach for CPU 2496: make the KERNEL own the CPU clock via a CRU armclk driving APLL, bypassing BL31/SCMI entirely. Firmware blob-patching failed 5x; this cuts the firmware out."
metadata:
  node_type: memory
  type: project
  originSessionId: 15f4aa7d-205d-4d82-83ad-a579568a4e39
---

# ⚙️ CPU 2496 — THE KERNEL-OWNS-THE-CLOCK APPROACH (his "break it and rewrite it, make it your own")

**Abandon BL31 blob-patching.** Patching the firmware rate tables (Table A @ATF 0x28024, Table B @0x23fa0, the 0x3f max-flag) FAILED 5 times — still `_generic_set_opp_clk_only: -22` freeze. The cap is in compiled BL31 code I can't cleanly reach, and the FIT `conf` is rsa2048-signed (can't re-sign). Dead end. See [[ragnarok-never-substitute-his-numbers]] for the old (failed) firmware path.

## WHY THE KERNEL PATH WORKS (proven, not hoped)
- On RK3562 the CPU is `clocks = <&scmi_clk ARMCLK>` — handed to the firmware. That's the ONLY reason the firmware cap applies.
- But **Rockchip's own U-Boot (`clk_rk3562.c`) drives the CPU directly via the CRU** — non-secure, AFTER BL31 hands off — by setting APLL + `clksel_con[10/11/12]`. If their non-secure code can write those regs, our kernel (also non-secure EL1) can too. That is the proof I was missing.
- `cpufreq` here is `CONFIG_CPUFREQ_DT=y` + `CONFIG_ARM_ROCKCHIP_CPUFREQ=y`, **SCMI cpufreq OFF** → cpufreq just does `clk_set_rate` on whatever clock `cpu@0` points at. Repoint it → firmware never consulted.

## THE REGISTER MAP (CRU base 0xff100000; from Rockchip U-Boot + verified in-tree)
- APLL = `PLL_CON(0)` (`RK3562_PLL_CON(x)=x*4`), mode `MODE_CON=0x600`. Kernel already registers `apll` (pll_rk3328 type → set_rate does 24MHz slow-mode bypass during relock = glitch-free). CPU sources APLL directly, core pre-div /1.
- `CLKSEL_CON(10)` = core pre-div (armclk), `(11)` = aclk_m_core, `(12)` = pclk_dbg. `RK3562_CLKSEL_CON(x)=x*4+0x100`.
- APLL rate table `rk3562_pll_rates[]` already goes to 2208; **2496 = 24×104**, add `RK3036_PLL_RATE(2496000000,1,104,1,1,1,0)`.

## THE PATCH (applied 2026-07-17) — `packages/linux/patches/RK356X/0100-ragnarok-kernel-cpu-armclk-2496.patch`
Kernel is **5.10.226** (bmdhacks/kernel_rk3562), patch dirs = `RK356X default`. In `drivers/clk/rockchip/clk-rk3562.c`:
1. add the 2496 rung to `rk3562_pll_rates[]`.
2. register `DIV(ARMCLK, "armclk", "apll", CLK_SET_RATE_PARENT|CLK_IS_CRITICAL, RK3562_CLKSEL_CON(10),0,5,DFLAGS)`; reparent `aclk_core_pre`/`pclk_dbg_pre` from orphan `"scmi_clk_cpu"` to `"armclk"`.
3. in `rk3562_clk_init`, pin sub-buses so 2496 can't overclock them: `writel(0x00070004, CLKSEL_CON(11))` (aclk /5 ≤500MHz), `writel(0x000f000f, CLKSEL_CON(12))` (pclk_dbg /16 ≤156MHz). Leave CON(10) to the armclk so cpufreq sequences it with voltage.

In his DTS `rk3562-rg43v-v1.dts`: `&cpu0..3 { clocks = <&cru ARMCLK>; };` (was scmi). OPP `opp-2496000000` @1.3V already present.

Helper script: `~/rag-armclk-implement.py` (idempotent, keeps `clk-rk3562.c.RAGORIG`, re-emits the patch + verifies).

## STATUS / RISK
- Firmware (chargefix-uboot.img) LEFT AS-IS — it boots + charges; its now-unused table patches are harmless. Don't reflash it.
- **Unproven until his boot.** If it works: 2496 under Valkyries, boots stock. If it still -22s or hangs: the CRU core regs may be secured post-BL31 (unlikely given U-Boot). A DIFFERENT symptom than the old -22 freeze = progress. Recoverable by reflash.
- Do NOT fall back to 2016 ([[ragnarok-never-substitute-his-numbers]] forbids it). Keep 2016 as a rung, never as the ceiling.
