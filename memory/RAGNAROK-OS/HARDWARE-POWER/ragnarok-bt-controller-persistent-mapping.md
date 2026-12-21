---
name: ragnarok-bt-controller-persistent-mapping
description: "Requirement (Cole 8/7): when a BLUETOOTH controller is paired/set up, his hotkeys + control mappings must be PERSISTENT and IDENTICAL to the handheld's own built-in controls — a BT gamepad behaves exactly like the device buttons (same button map, same hotkey scheme: hold-B/Select game menu, brake=L1/gas=R1, volume, etc.), and it survives reboots/reconnects. Universal for ALL handhelds. Tie into the BT setup + Thor/BT controller calibrator. NOT built yet — future work gated on BT controller pairing."
metadata:
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-07T14:59:50.085Z
---

# 🎮📶 BT controller = SAME hotkeys/controls as the handheld (persistent) — Cole 8/7

**His words (8/7):** *"When we do get the bluetooth and the controller set up with the bluetooth, make sure my hot keys and controls are persistent to that so they're all the same as they would be on the handheld."*

**The requirement:** A paired **Bluetooth controller must inherit the device's OWN control profile** — identical button mapping AND the full Ragnarok hotkey scheme (hold-B / Select game menu [[ragnarok-hold-select-game-menu]], brake=L1 / gas=R1 [[rg43v-controls-fix]], volume OSD, all hotkeys [[ragnarok-hotkey-scheme]]) — so using a BT pad feels EXACTLY like holding the handheld. It must **persist across reboots and re-pairings** (not reset each connect).

**Why:** Consistency/muscle-memory — he never wants to relearn or reconfigure controls just because he switched to a BT controller. "Same as the handheld," always.

**How to apply (when BT controller setup is built — future):**
- On BT gamepad connect (udev / ES input hook), **apply the same RetroArch + EmulationStation input config + hotkey mappings** the internal gamepad uses, onto the new pad (by GUID/name), and save it so it's remembered.
- Prefer a **shared hotkey/keybind layer** that applies to ALL detected gamepads (internal + BT), rather than a per-device one-off, so it's automatic and persistent.
- **UNIVERSAL** — all handhelds (RG43V / RG43H / RG52 Mini + v1), never one model [[ragnarok-everything-universal]].
- Ties into the **Thor / BT controller calibrator** [[ragnarok-auto-calibrator]] (the on-BT-connect calibrate+map flow) and the BT hardware work [[ragnarok-rg43v-husb311-done]] (BT = USB dongle, no internal radio [[ragnarok-bt-rk915-no-internal-radio]]).

**Status:** Captured requirement, NOT built. Gated on BT controller pairing being set up first. Do it when that lands.
