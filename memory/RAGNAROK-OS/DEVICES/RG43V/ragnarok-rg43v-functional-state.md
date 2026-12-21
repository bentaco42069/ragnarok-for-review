---
name: ragnarok-rg43v-functional-state
description: "Hardware/functional truth of the RG43V after the first real flash (boot, charging, BT, boot-speed, module-resync) — from live SSH debugging 2026-07-27"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T21:24:25.255Z
---

**First real flash of the finished image booted and RAN — which VALIDATES the scary part.** If the RK356X DTB, the DDR 4266 training blob, or the CPU 2496 / GPU 1100 clocks were wrong, it would have black-screened or bricked. It didn't. **The custom firmware + overclocks are functional.** That was the "impossible" part — it works. (His words + mine, 7/27 celebration.)

## Charging
- **Charge-while-ON: CONFIRMED working + FAST** — watched 6%→100% while working (the `max_input_current=2000` + `min_input_voltage` tuning). The earlier "0%" was a dead-battery fuel-gauge relearn on a fresh flash, NOT a charging bug. `power_dc2otg=<1>` is FINE — do not touch it.
- **Charge-while-OFF: UNTESTED** — needs the device actually powered off with a non-full battery. He couldn't test (didn't power off on reset + battery full). Still open.
- Plugging charger in auto-powers-the-device-on (should not) — still open, bootloader-level.

## Bluetooth — BROKEN at the DTB/driver level
`dmesg`: **`[BT_RFKILL]: rfkill_get_bt_power_state: rfkill-bt driver has not Successful initialized`** → no `hci0`, `bluetoothctl` = "No default controller available". RK915 combo chip: WiFi works, BT power driver fails to init. **Needs a DTB fix (boot partition) — NOT hot-patchable on a running device.** Firmware present (`rk915_fw.bin`, `rk915_patch.bin`, `rtl_bt`), UART `/dev/ttyS1`.

## Boot: slowness + second-boot black screen
- **Slow boot ROOT: `ragnarok-bt-takeover.service` = 31.8s** — it waits 30×sleep-1 for a BT adapter that never powers on (see above). **FIXED live: `systemctl mask` → symlink persists in `/storage/.config/system.d/`.** Unmask when BT is fixed.
- **Second-boot black screen**: `rockchip-drm: failed to parse loader memory` + `drm-logo@0: base 0 size 0 MiB` → u-boot framebuffer/logo not inherited by kernel → black gap between the 474ms `ragnarok-boot-progress` splash and ES drawing. DTB/splash-handoff fix (boot partition). He wants the Ragnarök splash to hold through it + faster.

## Modules/Doom keep "coming back" on reboot — SOLVED
`/usr/lib/autostart/common/001-sync-modules` re-copies `/usr/config/modules` → `/storage/.config/modules` **every boot**, restoring purged Tools. Live fix that persists: **`/storage/.config/autostart.sh`** (run by ragnarok-autostart.service, AFTER the sync) runs `ragnarok-datevar.sh &` and `( ragnarok-tools-clean.sh; ragnarok-tools-fix.py ) &`:
- `ragnarok-tools-clean.sh` = rm the stock launcher `.sh` + `/storage/.config/idtech` + `/storage/roms/idtech`.
- `ragnarok-tools-fix.py` = strip orphaned `<game>` entries from the modules gamelist (ES SHOWS them with the generic `tools-shieldmaiden.jpg` thumbnail otherwise) + fix File Manager's thumbnail.
- **DOOM hid in `/storage/.config/idtech/Doom.sh`** (a `retroarch prboom doom.wad` launcher) — that's why deleting the roms didn't kill it.

## Tools gamelist facts
The alekfull detailed view (`gamelists11.xml`) shows **`md_thumbnail`** (md_image is `visible=false`). Tool items carry both `<thumbnail>` (mostly their own art — correct) + `<image>`. See [[ragnarok-ondevice-theme-rootcause]] for the theme/live-fix workflow. All the app-menu items (Kodi/back-button/perf-modes/version/axes/help-bar SELECT) are ES-BINARY = need a rebuild; patchers written + wired, NOT yet live.
