---
name: ragnarok-dtb-pass-tested-targets
description: "7/30 NIGHT hardware-tested map for the RG43V DTB/bootloader rebuild pass. OTG/USB/BT/charge all tested LIVE. Collapses to TWO builds: bootloader (power) + one kernel DTB pass (USB-host/charge-current/BT). USB-host fix unlocks BOTH dongle + charge-while-hosting. Remaining Cole HW-tests: rumble + headphone jack only."
metadata:
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-31T13:29:51.225Z
---

# 🌳 RG43V DTB/BOOTLOADER PASS — TESTED TARGETS (2026-07-30 night, all HW-verified live on .54)

Cole's approach (his call, and correct): test every behavior on real hardware FIRST, then do the tree ONCE with known targets — not blind guessing that fixes 3 / breaks 2. Done tonight. It collapses to **TWO builds**:

## BUILD 1 — BOOTLOADER (u-boot; `not-save-power-en` + charge-animation)
All tested tonight, all bootloader-level (NOT kernel/DTB):
- charge-while-OFF (full shutdown doesn't charge)
- plug-in-while-off auto-powers-on (shouldn't)
- boot-with-charger = freeze/flaky (Cole isolated: charger-in-at-boot hangs, unplug = boots clean)
- red charge LED while off
Tree = `/home/builder/rk-uboot` (rk3562, has CHARGE_ANIMATION+FG_RK817+not_save_power_en); only `rk3562-evb` DTS exists → need an rk3562-rg43v DTS ([[ragnarok-uboot-charge-port-config]] has the nodes). Build is SAFE; only the FLASH is the ⚠️ MASKROM step. See [[ragnarok-fullshutdown-charger-restart-fixed]] [[ragnarok-chargefix-bootloader]].

## BUILD 2 — KERNEL DEVICE TREE
- 🔑 **USB PORT WON'T HOST (the big one).** Tested live: BT dongle via OTG splitter NEVER enumerates. Port stuck `mode=device`, extcon `USB-HOST=0` / `USB_VBUS_EN=0` (no 5V sourced), xhci host controller flaps register→deregister every ~5s. **ONE fix unlocks BOTH (a) dongle-hosting AND (b) charge-while-hosting** — they fail for the SAME reason (port never becomes a real host). Fix target = OTG role detection + VBUS/drvvbus sourcing in the usb2-phy/otg nodes. `power_dc2otg=1` and `dr_mode=otg` ARE in the tree but non-functional on HW (so it's NOT a wrong-value; the feature doesn't engage).
- **Charge speed.** Now ~3A; RK817 chip CEILING ~3.5A (regs `0xe4`=CHRG_OUT / `0xe5`=CHRG_IN, `0xde`=BOOST_OTG_CFG bit7=OTG_EN/bit4=BOOST_EN). ⛔ **5A is NOT possible — hardware limit, not a setting** (the 5A is his cable/block's rating, not what the charger draws). Input currently capped 1.5A. Battery ran COOL (18°C) = real thermal headroom to push toward 3.5A in the DTB.
- **Internal Bluetooth** = RK915 node `status="disabled"` → a DECISION not a test: enable it, or stay dongle-only (needs the USB-host fix above). BT init also failed at driver level (`rfkill-bt not Successful initialized`, see [[ragnarok-rg43v-functional-state]]).

## STILL OPEN / IN PROGRESS
- **Random hard RESET** (every few min). Cole CONFIRMED it resets even when fully charged → NOT a low-battery/recovery thing (my recovery theory was wrong). Ruled OUT: low battery (reset at 57%/4.13V/Good), thermal (18°C), software (no panic/watchdog/oops logged), RTC alarm (none). It's a hard PMIC power-cut that wipes the volatile journal. **FLIGHT-RECORDER LEFT RUNNING on the handheld** → `/storage/reset-recorder.log` (RAGREC loop, syncs each line so it survives the cut; does NOT auto-restart after a reboot → it captures the NEXT reset's final state then stops). **READ IT NEXT SESSION.** Prime suspect = the USB host-controller flapping every ~5s.

## COLE'S ONLY REMAINING HW TESTS (RG43V, quick)
- rumble/vibration (moto_gpio in tree — never confirmed working)
- headphone-jack audio switch (rk817-sound codec; extcon HEADPHONE toggles?)
- anything else physical that's annoyed him on THIS device.
⛔ Audio **CRACKLING = R40XX Pro Max (RK3326)**, NOT the RG43V — file on that port's list, don't chase it here.

## 🆕 UPSTREAM CHECK (Cole's call, 7/31): new ROCKNIX = `AveyondFly/distribution_rocknix` branch **`next`**. Result: NOT the charging fix.
Cole's sharp point (CORRECT): ROCKNIX isn't broken for its thousands of users — they're on OFFICIALLY-supported devices with proper per-device u-boot. **The RG43V is NOT a first-class ROCKNIX device**; it boots a bootloader BORROWED from the **RG52 Mini** (`u-boot-RK3562/package.mk` PKG_VERSION=`aislpc-rg52mini-stock`, prebuilt blob from bmdhacks/aislpc-bootloader-tool) → that's why charge-while-off/drain is broken here but not for others. On the RG43V's factory EmuELEC (its OWN bootloader) charging-off WORKED. **So the problem is RG43V+borrowed-bootloader, NOT ROCKNIX-the-OS.**
- **`u-boot-RK3562` in newest ROCKNIX = STILL the same RG52 prebuilt blob (verified).** The "RK356X: change 3566 generic uboot to bsp" commit (86eebc6, 7/4) only touched **RK3566-Generic** → switched it to the **JELOS BSP u-boot** (`github.com/JustEnoughLinuxOS/rk356x-uboot`, removed the not-save-power-en patch b/c BSP handles it natively). **RK3562 got NONE of it.** So updating does NOT fix off-state charging.
- **Charger patch `005-rk817-charger-fix-plug-detection.patch`: we ALREADY have it, byte-identical** (polls SYS_STS, restores CHRG_IN `0xe5`→`0xdb` on unplug, boot-time plug detect, DT `rockchip,charger-use-pmic-plug`). NOTE: live device read `0xe5=0xc8` (ILIM_SEL=0=lowest input) — worth checking if the patch is actually ACTIVE in the shipped image.
- **✅ PULLED `017-fix-bat.patch`** (7/24 gauge fix: after flash/hard-power-cut coulomb regs clear→false 0% while charged; now if coulomb disagrees w/ OCV by >10% FCC, trust OCV). Placed in `devices/RK356X/patches/linux/017-fix-bat.patch`, **dry-run applies CLEAN** to our kernel (`rk817_bat_not_first_pwron` @1618). Ships next build → kills the false-dead-battery reading. (WSL has NO internet — download via PowerShell to scratchpad, then place.)
- **BSP u-boot base for the real fix**: `JustEnoughLinuxOS/rk356x-uboot` — verify it supports rk3562, use as base to build the FIRST real RG43V charging u-boot (vs the rk-uboot/rockchip-linux base). No Kodi commit found in recent 50 (Cole thought there was one).
- Cole wants to A/B: flash stock-new-ROCKNIX to a SPARE card to prove off-charge still broken (same u-boot → expect yes). Don't overwrite the Ragnarök build.

## 🔒 7/31 — UPSTREAM ROCKNIX RG43V IMAGE HAS **NO** BT/USB FIX (verified from the actual image, not commits)
Cole's sharp call: check INSIDE the downloaded flashable image, not the commit log. Did it — decompressed `ROCKNIX-NEW-RK3562-20260710.img.gz` (`/home/builder/newimg/`), loop-mounted, `dtc`'d their `rk3562-rg43v.dtb`. Result: their `wireless-bluetooth` node = `status = "disabled"` — **byte-identical to ours.** Their USB = `dr_mode="otg"`, same `extcon=<0x36>`, `maximum-speed="high-speed"` — identical to ours line-for-line. So **ROCKNIX ships the RG43V with BT OFF and the same USB config we have — there is NOTHING to copy.** Nobody upstream enabled BT or fixed USB-host for this device. Enabling internal RK915 BT is OUR own DTB work + uncertain (its driver failed to init on-HW, see [[ragnarok-rg43v-functional-state]]). **Kodi**: their image lists it as a *Port* (per Cole's screenshot of the page); our OS already ships **Kodi 22** built in — not missing it. **Don't re-chase "maybe the new image has the BT/Kodi fix" — it doesn't.**

## ⚠️ Tonight's power DETOUR (do NOT repeat): I enabled `ragnarok-pmic-poweroff` + wrote RK817 SAVE regs chasing a drain — wrong turn, ALL reverted (masked + regs back to 0x00). Full story in [[ragnarok-fullshutdown-charger-restart-fixed]]. The drain/freeze were downstream of that; net state now = back to yesterday's config.
