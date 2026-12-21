---
name: ragnarok-otg-aca-software-path
description: "8/6 RE-CHECKED on live device: BT dongle + charging AT ONCE is NOT 'hardware-bound, no fix'. There IS a software path = kernel patch (suppress RK817 boost in host mode w/ external VBUS) + a powered ACA splitter. Supersedes the 'no software fix' conclusion."
metadata: 
  node_type: memory
  type: project
  originSessionId: fa5e0c84-676c-4181-8487-8cb72c2210c5
  modified: 2026-08-06T07:47:18.394Z
---

# 🔌🔋 OTG BT + CHARGING AT ONCE — SOFTWARE PATH FOUND (2026-08-06, re-checked per Cole's "check it again")
Was concluded "HARDWARE-BOUND, no software fix" -> [[ragnarok-bt-charge-typec-husb311-diff]]. Re-verified on the LIVE device + RK817 datasheet -> **there IS a software path.**

## Ground truth (live device: `ff740000.usb2-phy` extcon0)
- Charger detection = **SDP / CDP / DCP / SLOW-CHARGER** + USB-HOST + USB_VBUS_EN. **NO `ACA` state** -> the stock rockchip usb2phy driver does NOT natively detect ACA.
- RK817 OTG boost = regulator **`rk817-charger-otg_switch`** (`/sys/.../regulator.21/rk817-charger-otg_switch`). In host mode the driver turns this ON to source 5V VBUS -> that boost fighting an external supply = the inrush -> UVLO reset.
- RK817 datasheet: OTG boost and charging are **mutually exclusive** (boost forbidden while the port is charging). Confirmed.

## THE FIX (software — Cole builds the kernel)
1. **Powered ACA splitter** (external 5V injected + ID resistor ~36k for ACA-Dock) so external power runs the BT dongle AND charges the battery.
2. **Patch rockchip usb2phy / rk817-charger** so that in host mode WITH external VBUS present it does NOT enable its own boost (keep `otg_switch` OFF) and keeps the charge path alive. No boost => no inrush => no UVLO. Dongle runs off external VBUS + battery charges simultaneously.
3. Testable: with a powered splitter, force `otg_switch` disabled (regulator) and confirm the dongle enumerates + charging continues.

## Why it beats the old conclusion
"No software fix" was only true because the BOOST inrush trips UVLO. ACA-Dock AVOIDS the boost (external VBUS supplies it), so a driver patch that suppresses the boost in that case removes the entire failure. Both pieces are in Cole's control. Sources: RK817 datasheet (rockchip.fr V1.7); XDA ACA/OTG-charging kernel patches (opo_dwc3_otg; thread 3668119).
