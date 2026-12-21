---
name: ragnarok-max-clocks-2592-4266
description: "HIS max numbers as of 7/21: CPU rungs to 2592 (rail max 1.350V), RAM 4266 MT/s, GPU 1100 already at its rail ceiling. Why 2500 was never reachable."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T01:24:28.807Z
---

**2026-07-21 â€” he said "max it out at whatever it can without blowing the chip up (I heatsink the hell out of them)". These are HIS numbers now. NEVER walk them back.** ([[ragnarok-never-substitute-his-numbers]])

## CPU â€” 2592 MHz ceiling, shipped as RUNGS
The limit is **not cooling** â€” it's the rail. `vdd_cpu` = **RK817 DCDC_REG2, hard max 1.350V**. The PLL only lands on whole multiples of the **24 MHz** reference, so above 2496 the available steps are 24Ã—105/106/107/108:

| MHz | Volts | |
|---|---|---|
| 2496 | 1.300 | was the old ceiling |
| 2520 | 1.3125 | |
| 2544 | 1.325 | |
| 2568 | 1.3375 | |
| **2592** | **1.350** | **the regulator's maximum â€” nothing above this without hardware** |

**âš ï¸ 2500 WAS NEVER REACHABLE: 2500/24 = 104.167, not an integer.** That is why the build read 2496. **My error was picking the step BELOW his number silently instead of telling him 2500 wasn't on the menu.** He chose 2520 when told, then "max it out". All five ship as rungs so a rate this die won't hold is a one-step drop in the Performance Manager, **not** a reflash.

Where: PLL rows in `packages/linux/patches/RK356X/0100-ragnarok-kernel-cpu-armclk-2496.patch`; OPP blocks in `devices/RK356X/linux/dts/rockchip/rk3562-rg43v-v1.dts` (`&cpu0_opp_table`). Rockchip rate the part at 2.0GHz â†’ 2592 is **+29% over rated**, behind the Ride of the Valkyries consent gate; boots stock (perfmode restores Valhalla mode at power-on). 2016 stays a rung, never the ceiling.

âš ï¸ **Editing that patch = recompute hunk headers.** `F:\Claude\work\rehunk.py`, then validate with `/home/builder/rehearsal/validate_patch.py` (structural check, needs no pristine source). A reverse dry-run against an already-patched tree FAILS harmlessly â€” that is not malformation. My first validator counted the trailing blank line as context and falsely flagged the last hunk.

## RAM â€” 4266 MT/s = 4266 MT/s (the chip's rated speed)
`his 4266 eyescan DDR blob`, built from Rockchip's real LP4X **eyescan** firmware (see [[ragnarok-idb-stale-hash]] â€” the old blob's `eye_2d_scan_en` was a dead flag with no code behind it). 59208 bytes, fits the 59392-byte IDB region. `uart id=2` so training failures print on ttyS2.

**âš ï¸ NO FALLBACK RUNG.** The DDR blob boots at one speed â€” if the PHY can't train 4266 it black-screens and needs a reflash. `rk3562_ddr_2000MHz_eyescan.bin` is kept in `prebuilt/` so stepping back is a one-line change in `u-boot-RK3562/package.mk`, not a rebuild. 4266 is the RAM's own rating; it's the **RK3562 memory PHY** being stretched (Rockchip document 1392 MHz as its max) â†’ +53%.

## GPU â€” 1100 MHz is ALREADY MAXED, nothing to give
`vdd_gpu` is a **pwm-regulator on pwm7 with a 0.800â€“1.100V range set by the board's feedback network**. 1100 MHz already takes the full 1.100V. This is a genuine hardware wall, not a DTB cap â€” don't promise more.

## The other fix in the same build
`ragnarok-boot-progress.service` was **installed but never enabled** â€” disabled 7/17 for the old tty0 version that caused the black streaks, rewritten 7/18 to draw on the framebuffer, and the `enable_service` line never added back. Net effect: no black streaks AND no boot feedback â€” a static logo for minutes looking frozen, exactly what he complained about. Re-enabled in `packages/ragnarok/ragnarok-bios/package.mk` with the full history in the comment so it doesn't get disabled again for the stale reason.
