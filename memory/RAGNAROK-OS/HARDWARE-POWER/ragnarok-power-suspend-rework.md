---
name: ragnarok-power-suspend-rework
description: "Suspend RIPPED OUT (he hates it — kills WiFi/downloads). Power button: tap=screen-off (system stays UP), hold=off. FixShutdown fix already auto-runs; both manual tools deleted."
metadata:
  node_type: memory
  type: project
  originSessionId: 15f4aa7d-205d-4d82-83ad-a579568a4e39
---

# 🔌 POWER / SUSPEND / SHUTDOWN — reworked 2026-07-17 (coded into source)

> *"suspend turns off the power and if you're downloading something disconnects you… incredibly fucking unhelpful. Make sure that's gone. Suspend fuck that shit."*

## SUSPEND = DEAD (his demand)
Real suspend drops WiFi and kills active downloads. Ripped out:
- `packages/hardware/quirks/platforms/RK356X/030-suspend_mode`: default **`suspendmode mem` → `suspendmode off`** (the `suspendmode` script then writes `AllowSuspend=no` to sleep.conf → systemd/logind physically CANNOT suspend).
- Existing `ragnarok-suspend-kill.service` already runtime-masks sleep/suspend/hibernate targets each boot (belt + suspenders).
- STILL TODO: remove "Suspend System" row from the ES Quick-Access menu (`GuiMenu.cpp` `openQuitMenu_static`) — C++ edit + rebuild.

## POWER BUTTON: tap = screen-off (WiFi-safe), hold = off
- **`rocknix-fake-suspend`** is a FAKE suspend — screen off, mute, powersave, block input, LEDs off, but **system stays UP so WiFi + downloads keep running**. `input_sense` (system-utils) already calls it on KEY_POWER.
- Edited `rocknix-fake-suspend` `suspend()` → **pure screen-off that STAYS** (removed the auto-shutdown-after-delay that used to kill downloads). Next tap = resume (`do_resume_actions`).
- **logind** (`packages/sysutils/systemd/package.mk`): `HandlePowerKey=ignore` (input_sense owns the short press) + **`HandlePowerKeyLongPress=poweroff`** (hold = full off).
- Backups: `*.bak-nosuspend`. **Needs his boot to confirm the tap-vs-hold timing** (input_sense short-press vs logind long-press interaction).

## FIXSHUTDOWN (constant-restart bug) = already automatic
- The "device keeps rebooting / won't stay off" fix = clear RK817 `POWER_EN_SAVE0(0x99)` + `POWER_EN_SAVE1(0xa4)` to 0. This ALREADY runs on every shutdown via **`ragnarok-pmic-poweroff.service`** (`WantedBy=shutdown.target`, `enable_service`d) — derived from MOD_TOOLS FixShutdown.sh. No tool needed.

## TOOLS DELETED (he wanted them gone, not manual chores)
- `FixShutdown.sh` (fix is automatic) and `Toggle Power Button.sh` (obsolete) — removed from `emulators/package.mk` install_script list + files deleted. Backup: `package.mk.bak-2tools`.
- Art note: the **Brünnhild "laid to sleep"** painting (was for Suspend) now belongs to the **Screensaver** ([[ragnarok-option-menu-art]]).

Related: [[ragnarok-romfolder-button]] (tools menu), [[rg43v-charging-diagnosis]].
