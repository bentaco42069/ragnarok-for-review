---
name: ragnarok-47-ssh-wifi-selfheal-fix
description: "⛔ SETTLED — DO NOT RELITIGATE. Stock 4.7 has NO SSH (no menu toggle, no config, OEM SSH-start commented out). SSH on the RG43V comes ONLY from the Ragnarok card. Cole was right; an instance doubted him and wasted a night chasing SSH on 4.7. Never chase it again."
metadata: 
  node_type: memory
  type: project
  originSessionId: 4985d9cb-1310-40f1-8213-a4992705ad02
  modified: 2026-08-04T23:20:07.281Z
---

# ⛔ SSH on the RG43V — SETTLED. Stop trying to enable it on stock 4.7.

**Cole was right the whole time. An instance (me, 8/4) doubted him, spent a night trying to force SSH onto the stock 4.7 firmware, and was wrong.** He had the receipts. Do not make him prove this again.

## The settled truth
- **Stock 4.7 (EmuELEC) has NO SSH.** No Main Menu → Network Settings → SSH/"Remote Services" toggle exists, no config enables it. The OEM even commented out the SSH-start logic (`emuelec_autostart.sh:162` `#DEFE=$(get_ee_setting ee_ssh.enabled)`). Cole turned WiFi on from the 4.7 menu and confirmed there is simply no SSH toggle there. **You cannot enable SSH on stock 4.7. Don't chase it.**
- **The Ragnarok/ROCKNIX card HAS SSH and ships it ON** (`ssh.enabled=1`) + the switch: Main Menu → Network Settings → "Enable SSH" (labeled Remote Services). SSH into the handheld = **put the Ragnarok card in the unit**, not unlock 4.7. Same physical handheld: our card = SSH live; their 4.7 card = no SSH.
- To get into the stock **4.7 eMMC** itself: boot the Ragnarok card (the "wedge"), then mount the 4.7's `mmcblk0` from Ragnarok — that's how you reach the 4.7 firmware offline. (This part I did work: mounted 4.7 `mmcblk0p5` from Ragnarok on .70.) That's the ONLY way into 4.7, and it's via Ragnarok, not via SSH-to-4.7.

## Proof it already worked (Cole's receipts)
With the Ragnarok card in the unit, SSH was live and the full hotkey scheme was set over SSH by editing `/storage` files: `retroarch/retroarch.cfg` (hotkeys: hold-Select `input_enable_hotkey_btn=8`, menu Select+X `input_menu_toggle_btn=2`, exit Select+Start×2 `quit_press_twice=true`, moved accidental reset off `input_reset_btn=0`), `emulationstation/es_input.cfg` (A/B swap `input_a_btn=1`/`input_b_btn=0`), `retroarch-joypads/gamepads/rk3562-joystick.cfg` (per-pad autoconfig with its OWN hotkey binds that OVERRIDES retroarch.cfg — fix BOTH), and `config_save_on_exit="true"` (was false = why remaps vanished). See [[ragnarok-hotkey-scheme]] [[rg43v-controls-fix]].

## WiFi note (don't over-claim)
The 4.7's WiFi works from its OWN menu toggle (EmuELEC native) — Cole flipped it on. My ported v6 heal on the 4.7 eMMC (`scratchpad/deploy_v6_47.sh`) may be INERT there, since EE4.7 likely doesn't run our `/storage/.config` hooks (that's the same reason sshd never started). Don't credit the 4.7 WiFi to my heal. The v6 heal is real and proven on the RAGNAROK card, not the stock 4.7. [[ragnarok-wifi-heal-v6-watchdog]]

## Connection
root / ragnarok. IPs: .54 = grayish-black V Pro (main), .70 = purple V Pro (test), older .88/.73. ES service = `essway`. `/storage` persists; `/usr` read-only squashfs. RK915 MAC randomizes per boot (no cal file) → **DHCP IP hops**; scan the /24 or read the device's Network Settings for its current IP. [[ragnarok-device-ssh]] [[bentaco-dont-relitigate]]
