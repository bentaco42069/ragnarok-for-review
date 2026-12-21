---
name: ragnarok-charger-boot-freeze-answer
description: "8/6 ANSWER (mechanism CORRECTED): charger-at-boot freeze + charge cluster. RG43V does NOT build u-boot from source — it dd's a PREBUILT chargefix-uboot.img (aislpc-rg52mini-stock). That blob ALREADY has not-save-power-en + charge-anim CODE, but it's the RG52-Mini's board config (wrong board) → charge-while-off/drain/freeze stay broken on the RG43V. Fix = ship an RG43V-config u-boot (rg43v-uboot-chargefix.img is already in tree, unused) via MASKROM flash. NOT a build-from-source patch."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T19:48:43.405Z
---

# 🔋🧊 CHARGER-AT-BOOT FREEZE — the answer (2026-08-06, re-verified per Cole)
Symptom (Cole isolated): charger plugged in AT boot -> device hangs mid-boot; unplug -> boots clean -> [[ragnarok-fullshutdown-charger-restart-FIXED]] [[ragnarok-dtb-pass-tested-targets]]. It's a **BOOTLOADER (u-boot) hang** on the charge-at-power-on path, NOT kernel.

## ⛔ ROOT CAUSE — CORRECTED 8/6 (my first mechanism was WRONG; re-audit caught it)
⛔ **WRONG (what I first wrote):** "the fix = `005-rk817-not-save-power-en.patch` in u-boot-RK3566-Specific which RK356X builds." **The RG43V does NOT build u-boot from source** — `u-boot-RK3562/package.mk` has `PKG_URL=""` (`PKG_VERSION=aislpc-rg52mini-stock`) and just `dd`s the **prebuilt `prebuilt/chargefix-uboot.img`** into the boot region. u-boot-RK3562 has NO patches dir; the `005-not-save-power-en.patch` lives in **u-boot-RK3566-Specific**, which RK3562 NEVER uses.
✅ **RIGHT:** the **shipped `chargefix-uboot.img` ALREADY contains `not-save-power-en` + the full charge-animation code** (strings-verified: "enter charging", "Enable charge animation display", "not-save-power-en"). So the fix CODE is already in the shipping u-boot. The reason charge-while-off / drain / freeze remain = the blob is the **RG52-Mini's u-boot — right code, WRONG board config**, not the RG43V's own [[ragnarok-chargefix-bootloader]]. Same code, wrong board → the charge path doesn't engage on the RG43V.
🔧 **CANDIDATE FIX ALREADY IN TREE:** `u-boot-RK3562/rg43v-uboot-chargefix.img` exists (also has not-save-power-en) but package.mk ships the RG52 `chargefix-uboot.img` instead. NEXT: verify rg43v-uboot-chargefix.img's embedded board config = RG43V, then point package.mk at it (or use the RG43V factory EmuELEC uboot ba36895) → MASKROM flash to test (Cole's GO; revert kit `rocknix-uboot-REVERT.img`). (Kernel patch `005-rk817-charger-fix-plug-detection` present/wired but the freeze is u-boot.)

## SAME cause = the WHOLE charge cluster
freeze-at-boot, charge-while-off gap, plug-in-turns-on, no red LED -> all = old SD bootloader + fixes-built-not-deployed. One deploy fixes all.

## THE FIX (deploy the built u-boot)
1. **Fresh-flash the SD** with the current build (cleanest — carries the good u-boot), OR raw-write the built u-boot to sector 64/16384 (⚠️ brick-prone; MASKROM+RKDevTool recovery ready -> [[ragnarok-maskrom-unbrickable-recovery]]).
2. **Order matters vs the eMMC install:** the eMMC installer CLONES the SD's front INCLUDING u-boot -> so fix the SD's u-boot FIRST, THEN run "Install Ragnarok Over EMMC" [[ragnarok-emmc-diagnosis-solved]] and the eMMC inherits the good u-boot (charge-while-off + no freeze). Doing eMMC install with the current bad SD u-boot would carry the freeze onto the eMMC.
- Workaround now (Cole's documented): boot UNPLUGGED, plug in once fully up (charge-while-on works); or pull SD -> eMMC's stock loader charges-while-off.
