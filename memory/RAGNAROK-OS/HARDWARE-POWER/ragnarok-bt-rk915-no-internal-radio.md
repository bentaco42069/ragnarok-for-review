---
name: ragnarok-bt-rk915-no-internal-radio
description: "DEFINITIVE (proven 7/31 by dissecting upstream's OWN working image): Cole's RG43V is the rk915 hardware variant = WiFi-ONLY silicon with NO internal Bluetooth radio. Upstream's 'BT works for pads+audio' is the OTHER variant (aic8800D80 = WiFi+BT combo). On Cole's unit, BT = USB dongle ONLY, gated by the same USB-host fight as charge-while-hosting. Do NOT promise internal BT or relitigate; no firmware adds a radio that isn't in the chip."
metadata:
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-31T15:01:28.612Z
---

# 🔵 RG43V BLUETOOTH — Cole's rk915 chip has NO internal BT radio (PROVEN 7/31)

Cole was adamant ("there's a built-in BT chip, why didn't we make it work") and ordered a full
dissection of the upstream AURKNIX image (`ROCKNIX-NEW-RK3562-20260710.img.gz`) — the one his OS is
built from, which lists BT working for controllers + audio. I mounted it and compared file-by-file.

## THE HARDWARE TRUTH (evidence, not theory)
- The RG43V ships in **two chip variants**, auto-picked at boot by `dtbselect` (`device_trees/`):
  - `rk3562-rg43v.dtb` → **aic8800D80** = WiFi **+ BT combo**
  - `rk3562-rg43v-v1.dtb` → **rk915** = **WiFi ONLY** ← **COLE'S UNIT**
- **Cole's chip = rk915**, proven: his WiFi heals via the `rk915` driver ([[ragnarok-wifi-connect-heal]]); a wrong WiFi driver wouldn't bind at all.
- `rk915.ko` module: **zero** bluetooth/hci strings; description = *"Driver for Rockchips RK915 SDIO WiFi Devices."* No companion BT module exists.
- `aic8800_bsp.ko` (other variant): FULL of BT — `AIC_BLUETOOTH`, `aicbt_init`, `aicbt_patch_table_load`; ships BT firmware `aic8800/fmacfwbt_8800d80_u02.bin`. **That** is where upstream's "BT works" comes from.
- DTB `wireless-bluetooth` node = bare `status="disabled"` **stub with NO power/reset GPIOs** — identical in their rk915, their aic8800, AND ours. Not a disabled real chip; there's no BT radio wired on the rk915 board.

## WHAT'S IDENTICAL between their working image and ours (we are missing NOTHING)
- BT driver stack: same 9 `drivers/bluetooth/*.ko` (`btusb`, `hci_uart`, `btrtl`, `btbcm`…), `hciattach`, `bluetooth.service`, `/etc/bluetooth/*`, `modprobe.d/bluetooth.conf` (`options btusb reset=1`).
- USB OTG port: `usb@fe500000` dwc3 `dr_mode="otg"`, same `extcon`, host EHCI/OHCI disabled — byte-identical. The ONLY USB diff is OURS has EXTRA `power_dc2otg` (our charge-while-OTG work). Upstream does nothing special to host USB.

## CONCLUSION / FORWARD PATH
- **Internal BT on Cole's unit = impossible** (no radio in the silicon). Cross it off — per Cole "if we don't need to do it, don't." No firmware/driver can add it.
- **BT for Cole = a USB dongle**, via the OTG port. His dongle-via-OTG-Y-splitter didn't work = runtime **host-mode / VBUS power / cable**, NOT a missing upstream fix (DTB+drivers identical). This is the SAME lever as **charge-while-hosting** → one USB-host effort wins both. Needs his device powered on to test (HW-in-the-loop); do NOT bake an untested `dr_mode="host"` force — it could break charging on his only port. See [[ragnarok-dtb-pass-tested-targets]].

Dissection scripts: scratchpad `bt-step*.sh`. Upstream image dissected at `/home/builder/btdissect/` (cleaned after).
