---
name: ragnarok-drain-anim-uboot-cluster
description: "8/6 CONFIRMED Cole was RIGHT: energy-drain-WHILE-OFF + missing charge/boot ANIMATION both never went away, both = the OLD SD u-boot (fix built-not-deployed). drain-while-off = off isn't truly off (fix: not-save-power-en); animation+red-LED = charge-screen mode (fix: rockchip,uboot-charge). Same cluster as the freeze. Do NOT repeat the 7/30 register-zero."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T08:38:45.220Z
---

# 🔋🎞️ DRAIN-WHILE-OFF + CHARGE/BOOT ANIMATION — Cole was RIGHT, both still open (2026-08-06)
Cole (8/6): the energy drain while off NEVER went away; asked me to verify he was right about it + the boot/charge animation. **He is right on BOTH** — the record backs him. I wrongly folded these into a vague "charge-while-off" and failed to flag them in the sweep.

## Both = the OLD SD u-boot (same cluster as [[ragnarok-charger-boot-freeze-answer]])
- **Drain-while-off:** the device's "off" is NOT truly off — the old SD u-boot half-powers the rails instead of a clean power-off, so it drains. Fix = u-boot **`not-save-power-en`** (truly-off state) -> [[ragnarok-fullshutdown-charger-restart-FIXED]] [[ragnarok-chargefix-bootloader]]. ⚠️ The POWERED-OFF drain — SEPARATE from the screen-off idle drain (RK915 WiFi ~114mA, already fixed by smart-wifi -> [[ragnarok-0804-power-drain-measured]]).
- **Charge/boot animation + red LED while off:** the old SD u-boot lacks the charge-screen mode, so plug-while-off restarts/does nothing instead of the charge animation. Fix = u-boot **`rockchip,uboot-charge`** (charge-screen: battery animation + red LED, SoC barely awake, does NOT boot) -> [[ragnarok-charge-led-red-dot]] [[ragnarok-restart-plugged-charge-animation]].

## The good u-boot (BUILT, not deployed) has BOTH
`/home/builder/rk-uboot` + the RK356X u-boot package carry `not-save-power-en` + charge-animation. The RG43V's own factory `uboot.img` (ba36895, U-Boot 2017.09-gf553c11) has both too. **Deploy it (fresh-flash / MASKROM) -> drain-while-off STOPS + charge animation + red LED + no freeze + no auto-boot + charge-while-off, all at once.** They "never went away" because the fix was built but never flashed onto the boot region (file updates skip sectors 64/16384).
⚠️ Do NOT repeat the 7/30 `pmic-poweroff` register-zeroing (0x99/0xa4) — it made the drain WORSE and was reverted. Registers don't fix it; the bootloader does.
