---
name: ragnarok-fullshutdown-charger-restart-fixed
description: "⛔ 7/30 NIGHT REVISED: pmic-poweroff STOPPED the full-shutdown-plugged restart (confirmed) BUT clearing RK817 0x99/0xa4=0 on EVERY shutdown corrupted the OFF-state → drains/turns-back-on/won't-charge. FREEZE persists even with pmic-poweroff removed = a SEPARATE older auto-restart hang, NOT this service. Real fix = stock bootloader (not-save-power-en). NOW MASKED + cut from source."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-31T02:23:20.217Z
---

# 🔋✅ Full-shutdown-restart-while-charging = FIXED (2026-07-30 ~3pm, HARDWARE-VERIFIED by Cole)

**This supersedes the old "everything broken" charging notes** ([[ragnarok-power-charge-BROKEN]] is now largely STALE). Current reality on the live device (hostname `Ragnarok`, DHCP IP hops — scan with `scratchpad/find-device.sh`):

## 🧊 7/30 NIGHT — FREEZE ROOT-CAUSE ISOLATED BY COLE (huge): **charger-present-AT-BOOT = freeze; unplug = boots clean.**
Cole's own test, twice: reset the device **while the charger was plugged in → hung/froze mid-boot**; **unplug the charger, reset → boots ALL the way through, no freeze.** So the freeze is the **SD bootloader's charge-at-power-on path hanging** — when u-boot powers on and detects the charger it tries its charge routine and hangs; no charger = skips it = normal boot. This is the SAME broken bootloader charge handling behind plug-in-turns-on / no-red-LED / charge-while-off. **NOT caused by my register writes or reads** (freeze predates them + is charger-gated). Workaround for now: **boot UNPLUGGED, then plug in once fully up** (charge-while-on works). ⛔ Never boot with charger already inserted until the bootloader is fixed. This precisely localizes what the bootloader/u-boot fix must solve.

## 🩹 7/30 NIGHT — REGRESSION = the pmic-poweroff service I ENABLED today. REVERTED. (my SAVE-register theory was a MISFIRE.)
**COLE'S DEFINITIVE FACTS (take at face value, stop theorizing against them):** *Yesterday* (7/29) he reset the device **many times, plugged in the whole time** (testing font/color persistence) and it **NEVER froze**; it also held **100% plugged in overnight, zero drain**. So the freeze-with-charger AND the drain-while-off are **NEW today (7/30)**, caused by something I changed today — NOT a pre-existing bootloader bug (I kept wrongly calling it that).
**The one real delta from yesterday = I ENABLED `ragnarok-pmic-poweroff.service` today** (yesterday it was NOT running). That service (`i2cset 0x99 0` + `0xa4 0` at every shutdown) is the only power change. → **FIX = mask it (done) so it's OFF like yesterday.**
**⚠️ My "restore SAVE regs to 0xff/0x27" was a MISFIRE — do NOT repeat it.** POWER_EN_SAVE (0x99/0xa4) is only read at power-**ON** to restore rails; it does NOT control the power-OFF / drain-while-off state. So writing them never addressed the drain. The freeze also happened with BOTH SAVE=0 AND SAVE=0xff/0x27 → SAVE value does not determine the freeze. **REVERTED my write back to 0x00 (`scratchpad/revert-today.sh`)** so the chip is exactly as before I touched it.
**State after revert (7/30 ~10pm):** pmic-poweroff masked/inactive; 0x99=0x00 0xa4=0x00; battery recovering (24%→53%, 4.13V, 18°C, charging while on). ⏳ HW-CONFIRM PENDING: let it charge to full, then Cole tests — off+plugged should HOLD (no drain), and boot-with-charger should not freeze — i.e. back to yesterday. If it STILL regresses after this + a full charge, the cause is something else today (dig further; "other things happened" per Cole) — do NOT blame the bootloader reflexively.
**Bootloader/DTB u-boot still WANTED next** as the permanent fix (+ faster charge, red LED, plug-in-turns-on). Tree `/home/builder/rk-uboot` (has CHARGE_ANIMATION+FG_RK817+not_save_power_en); need an rg43v DTS ([[ragnarok-uboot-charge-port-config]]). Build is safe; only FLASH is the ⚠️ step. Charge-speed: input capped 1.5A + charge 2A; battery cool (18°C) so real headroom — do in the DTB/bootloader pass, NOT a live poke.

## ⛔ 7/30 NIGHT — ACCURATE TIMELINE (reconstructed from the session .jsonl message-by-message; supersedes my earlier WRONG "the service caused the freeze" claim)
**Baseline this morning (pmic-poweroff was OFF on his running image):** fast-shutdown → stayed off + CHARGED ✅; full-shutdown-while-plugged → instantly RESTARTED ❌. That was his "some of it was working" state.
**I ENABLED `ragnarok-pmic-poweroff.service`** (manufacturer FixShutdown; `i2cset 0x99 0x00` + `0xa4 0x00` at shutdown). Effect Cole HW-confirmed: full-shutdown-while-plugged now **STAYS OFF** ✅ (the real, working part). BUT it clears those regs on **BOTH** fast+full shutdown (both hit shutdown.target).
**Then it got WORSE than the baseline:** now discharges-while-off, **turns back on either way after a few minutes**, freezes on the auto-restart, doesn't charge. Leading cause: zeroing POWER_EN_SAVE corrupts the clean OFF-state (half-powers instead of truly off).
### 🔑 TWO THINGS I GOT WRONG (Cole caught both)
1. **The FREEZE is NOT caused by pmic-poweroff.** Cole confirmed the **freeze STILL happens with the service fully removed.** So the freeze is a **separate, older auto-restart hang** (manual BUTTON restart = full boot; uncommanded/AUTO restart = freeze). Do NOT keep blaming the service for it.
2. **The plug-in-while-off restart is NOT that register.** Live read: `POWER_EN_SAVE` was **already 0** and it STILL powered on → charger-INSERT power-on is deeper PMIC/bootloader, not 0x99/0xa4.
### State of the service now
- `systemctl disable` was NOT enough — the IMAGE carries its own enable-symlink (`/usr/lib/systemd/system/shutdown.target.wants/...`, read-only squashfs). Fix = **`systemctl mask`** → `/storage/.config/system.d/ragnarok-pmic-poweroff.service → /dev/null`. Verified `is-enabled`=masked, `is-active`=inactive.
- **Cut from build source** (`packages/rocknix/package.mk` L102 commented out).
- ⚠️ Masking stops FUTURE clearing but does NOT restore the value already wiped — the current OFF-state stays corrupted until the regs get a clean value (u-boot re-save on a clean masked shutdown cycle, OR a verified register restore). **Cole did a button restart and the freeze still happened → so either u-boot isn't re-saving, or the freeze is the separate hang. UNRESOLVED — needs a read-only live reg check to know.**
### The one clean fix (all archives agree)
Stock bootloader with **`not-save-power-en`** + charge-animation (his ChargeFix kit / eMMC's own loader) = stops restart + charge-while-off + red LED + no freeze, WITHOUT the register hack. MASKROM flash, recoverable, but the ⚠️ can't-fuck-up step. ba36895 blob killed his boot splash on the SD (7/28) → not a plain swap. **Documented physical workaround: pull the SD card → device runs off the eMMC's stock loader which DOES charge-while-off (red LED).**
### Immediate stabilization (told Cole)
Keep it **plugged in + powered ON** (charge-while-on works) so it doesn't deep-drain (which scrambles the gauge). "Off" is the broken state right now.

## ⚠️ 7/30 EVENING RE-TEST (hardware-confirmed, supersedes the rosier read below)
- **Full shutdown while plugged → STAYS OFF (no restart) ✅ but does NOT charge** (sat at 48%, no climb). So the pmic-poweroff fix stops the restart but the truly-off state doesn't charge.
- **Plug charger in while already off → RESTARTS (turns on) ✅CONFIRMED bug.** The pmic-poweroff clear (0x99/0xa4, already read as 0 live) does NOT stop the charger-INSERT power-on — different mechanism. Register map: `POWER_EN_SAVE0/1`=0x99/0xa4, `SYS_CFG`=0xf1-0xf4, `ON_SOURCE`=0xf5 (read 0x40), `PLUG_IN` int bits in rk808.h ~L751. The real fix = u-boot `not-save-power-en` (patch `u-boot-RK3566-Specific/patches/005-rk817-not-save-power-en.patch` — adds a DT bool; rk8xx_probe skips saving POWER_EN) = BOOTLOADER, our blob lacks it.
- **Only FAST shutdown charges-while-off.** So: fast-shutdown-off = charges (works); full-shutdown-off = clean+stays-off but no charge; plug-in-while-off = restarts. All three of these + the red-LED-while-off = the SAME bootloader charge-while-off gap. ⛔ Cole is DONE hearing "bootloader" — log it, don't harp.

## What works NOW (Cole confirmed on hardware 7/30)
- **Charging while OFF: WORKS.** Went ~80% → full while off. (Only tested via Fast Shutdown; the fix below should make Full work too.)
- **Fast Shutdown + plugged → stays off, charges** (no light). ✅ always worked.
- **Full "Shutdown System" + plugged → NO LONGER restarts.** ✅ FIXED (was: instantly powered back on).

## The bug + the fix
- Symptom: Full/graceful shutdown while charger plugged → device powered off then the **charger presence instantly powered it back on** (auto-power-on). Fast shutdown (`poweroff -f`-ish) avoided it. Both ES options actually run the same `shutdown -P -h now` (`Utils::Platform::runShutdownCommand`), so the difference is the graceful teardown letting the RK817 arm a power-on.
- Root cause: RK817 **power-on-save registers** (script calls them POWER_EN_SAVE0/1 = regs `0x99`/`0xa4` on i2c bus 0 addr 0x20) get left in a "power on when charger present" state.
- **FIX = enable the purpose-built service** `ragnarok-pmic-poweroff.service` (was **disabled**). It runs `/usr/bin/ragnarok-pmic-poweroff` which `i2cset`s 0x99 and 0xa4 to 0 before `shutdown.target` (Conflicts=reboot.target, so it does NOT affect restarts). Command used: `systemctl enable ragnarok-pmic-poweroff.service` → symlink landed in **`/storage/.config/system.d/shutdown.target.wants/`** (persistent ext4, survives reboot).
- Source: script at `projects/ROCKNIX/packages/rocknix/sources/scripts/ragnarok-pmic-poweroff`; unit at `packages/rocknix/system.d/ragnarok-pmic-poweroff.service`. The build IMAGE already enables it (image/system .../shutdown.target.wants) — Cole's running image had it disabled (older image / got disabled), hence the manual enable.

## Ruled OUT (don't re-chase): RTC wakealarm (none set), kexec (none), ES shutdown-event scripts (none), systemd-kexec.

## STILL OPEN
- **No charge LED / light** while charging (off or on). There is **NO kernel LED node** for it (only `mmc0::` in /sys/class/leds) → the charge light must be driven by the **RK817 PMIC directly** (or a GPIO not in the DTB). While OFF, only PMIC/u-boot can drive it. Also a **`powerled.disabled`** SystemConf toggle exists ("Slökkva Á Aflljósi / Disable Power Led", GuiMenu ~line 2498). Next: check RG43V has a charge LED wired + RK817 charge-LED config in DTB.
- dmesg still logs `rk817-battery: zero_reserve_dsoc missing!` + `low_power_sleep missing!` — missing DTB props (from [[ragnarok-power-charge-BROKEN]] leads); not needed for the fix above but relevant to power/charge tuning.
- Didn't test the two RESTART options or the power-BUTTON shutdown behavior yet.

Links: [[ragnarok-power-charge-BROKEN]] (now stale) [[ragnarok-uboot-charge-plan]] [[ragnarok-device-ssh]].
