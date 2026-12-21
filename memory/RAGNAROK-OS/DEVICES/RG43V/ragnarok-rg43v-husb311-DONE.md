---
name: ragnarok-rg43v-husb311-done
description: "✅ 8/6 THE BT+CHARGE DTB FIX IS DONE + COMPILE-PROVEN. HUSB311 Type-C block ported from the RG52 Mini into rk3562-rg43v.dts (covers BOTH RG43V wifi variants — plain + v1/RK915 — since dtbselect lists both) — charger extcon→usbc0, dwc3 usb-role-switch, u2phy_otg vbus-always-on. Compile-verified all 6 RK3562 boards; both RG43H variants untouched. This was \"the whole point of the OS.\" Remaining = flash-test the interrupt pin."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-06T21:56:47.704Z
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
---

✅ **8/6 — THE DTB WORK IS DONE.** The BT+charge Type-C fix (the whole point of the OS) is now baked into the build SOURCE and compile-verified + wiring-proven. This is what Cole made me finish BEFORE the build (he cancelled a premature build for skipping it). [[ragnarok-rg52mini-bt-charge-3pieces]] was the 3 staged pieces that PROVED each capability; THIS is them combined into one working DTB.

## What was added (all in `rk3562-rg43v.dts`)
Ported verbatim from `rk3562-rg52mini.dts` (Cole: RG43V internals are identical to the Mini). ⚠️ **Put in `rk3562-rg43v.dts`, NOT the v1 leaf** — `dtbselect` is an INTERACTIVE picker listing BOTH "RG43V Pro" (`rg43v.dtb`) and "RG43V Pro v1 (RK915 WiFi)" (`rg43v-v1.dtb`); the USB-C chip is on the board regardless of wifi module, so a leaf-only fix would silently miss anyone who picks the plain entry. `rg43v-v1.dts` #includes `rg43v.dts` so it inherits it; both RG43H variants (`rg43h.dts` / `rg43h-v1.dts` → include `rg43h.dts`, NEVER `rg43v.dts`) correctly do NOT get it (no chip, keep legacy usb2phy). Was first put in the v1 leaf, then MOVED UP 8/6 (backups `*.dts.bak-pre-husb311move`).
1. `#include "dt-bindings/usb/pd.h"` (for the PDO_FIXED macros).
2. **Charger extcon repoint**: `&rk817 { charger { extcon = <&usbc0>; } }` → overrides rg43h's legacy `extcon = <&u2phy>`. THIS is the charge-detect-from-Type-C link. (power_dc2otg=1 already in rg43h base.)
3. **`&i2c2` → `usbc0: husb311@4e`** node (compatible `hynetek,husb311`, reg 0x4e, interrupt `<&gpio0> RK_PB7 IRQ_TYPE_LEVEL_LOW`, pinctrl `usbc0_int`, `vbus-supply = <&otg_switch>`, role-switch endpoint → dwc3, `usb-c-connector` w/ dual data+power PDOs).
4. **`&usbdrd_dwc3`**: `/delete-property/ extcon;` + `usb-role-switch;` + role-switch endpoint → usbc0.
5. **`&u2phy_otg { rockchip,vbus-always-on; }`** (holds VBUS up in host mode).
6. **`&pinctrl { usb-typec { usbc0_int: usbc0-int { rockchip,pins = <0 RK_PB7 RK_FUNC_GPIO &pcfg_pull_up>; }; }; }`**.

The edit was applied by an idempotent Python script (run in WSL as `builder`, pure LF, no CRLF) — direct source edit, NOT an ES-style patcher (DTS source in `projects/` is NOT re-fetched on clean build, so it persists; same place the OC lives).

## Why the anchors all resolve on the RG43V (verified, not guessed)
- `otg_switch` regulator: defined in the **kernel's** `rk3562-rk817.dtsi` (line 231, `otg_switch: OTG_SWITCH`), included by BOTH Mini and RG43V (RG43V via `rg43h.dts` line 12). Not a Mini-only thing.
- `&i2c2`, `&u2phy_otg`, `&usbdrd_dwc3` (darkos line 643), `&pinctrl` — all in the shared RK3562 chain. `RK_PB7` on gpio0 was free (nothing else claimed it).
- RG43V stock eMMC confirmed `husb311@4e` on i2c2 → the chip physically exists on the RG43V.

## ✅ COMPILE-PROVEN — ALL 6 RK3562 boards (kernel dtc, real build's -@ / -Wno-* flags)
- `rk3562-rg43v.dtb` ✅ + `rk3562-rg43v-v1.dtb` ✅ — both carry `hynetek,husb311` (fix reaches whichever dtbselect entry is picked).
- `rk3562-rg43h.dtb` ✅ + `rk3562-rg43h-v1.dtb` ✅ — **0 husb311** (legacy path, no dangling `<&usbc0>`).
- `rk3562-rg52mini.dtb` ✅ + `rk3562-rg52mini-v1.dtb` ✅ — own husb311, no regression.
- **Wiring proven in BOTH decompiled rg43v + rg43v-v1 dtbs:** charger `extcon` phandle **== husb311 phandle (0x4a==0x4a)** ✅; `usb-role-switch` present; `extcon` deleted from dwc3; `rockchip,vbus-always-on` present; `usbc0-int` pin group present.

## ⚠️ The ONE on-device unknown (flash-test validates it)
The interrupt pin `gpio0 RK_PB7` was copied from the Mini on Cole's "internals are identical." Compile is safe either way; if the Type-C controller doesn't respond on the real RG43V (dongle not hosted, or no charge-while-host), the interrupt routing is the first variable to check against the RG43V stock eMMC DTB. Cole is making a V Pro card + a Mini card precisely to test this.

## Next
DTB work COMPLETE → this clears the gate for the ONE build (V Pro card + Mini card, universal image `Ragnarok-BT-OS-V.072915061518.img.gz` [[ragnarok-image-filename]]). ⛔ Build ONLY on Cole's explicit "go" — he just cancelled one for being premature. See [[ragnarok-newpc-wsl-setup]] (build env), [[NEVER-GUESS-verify-or-dont]].
