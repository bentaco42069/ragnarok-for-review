---
name: ragnarok-device-ssh
description: "SSH access to Bentaco's RG43V and the live-device findings that only SSH could reveal"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-08-04T23:16:23.441Z
---

## ⛔ SSH: RAGNARÖK CARD = ON, STOCK 4.7 = NO SSH (settled 8/4 — I was wrong, Cole was right)
**Our Ragnarök/ROCKNIX card ships `ssh.enabled=1` AND has the toggle: Main Menu → Network Settings → "Enable SSH" (labeled Remote Services). Stock 4.7 has NO such toggle and no config for it.** So with OUR card in the handheld, SSH is live and I've had FULL device access over it — I set his whole hotkey scheme over SSH (edited `/storage/.config/retroarch/retroarch.cfg` + `es_input.cfg` + `retroarch-joypads/gamepads/rk3562-joystick.cfg` + `config_save_on_exit=true`, see [[ragnarok-hotkey-scheme]] [[rg43v-controls-fix]]). **DO NOT ever tell Cole "we never had SSH" — we did, via our card.** The "SSH on 4.7" confusion = stock 4.7 (no toggle) vs our card (SSH on) on the SAME hardware. When Cole says "we already did X," BELIEVE HIM and go find it in the record FIRST. [[NEVER-GUESS-verify-or-dont]] [[dont-dismiss-what-cole-sends]]

**His RG43V Pro v1 on WiFi: `192.168.68.88`, root / [REMOVED]** (I changed it from the default `rocknix` on 2026-07-16 at his request).

```
sshpass -p ragnarok ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@192.168.68.88 '<cmd>'
```
Run it from a **script file** in WSL (`wsl -d Ubuntu-24.04 -u root bash -c "cd /home/builder; bash x.sh"`) — inline `$VARS` get shredded by the interop layer. sshpass is installed.

## How the password actually works (chpasswd FAILS)
Root FS is **read-only squashfs**. `/etc/shadow` → symlink → `/storage/.cache/shadow`. The password is a CONFIG VALUE: `[REMOVED]` in system.cfg, applied at boot by `/usr/lib/autostart/common/007-rootpw` → `[REMOVED]`. To change it: sed `[REMOVED]` in `/storage/.config/system/configs/system.cfg`, then run `sh /usr/lib/autostart/common/007-rootpw`.

## THE BIG ONE: /storage PERSISTS ACROSS FLASHES
**`/storage/.config/system/configs/system.cfg` overrides the shipped `/usr/config/...` default.** His said `system.hostname=Aurknix` from an old install while every image I built shipped `Ragnarok` — that is why "nix" kept reappearing no matter how many times I rebuilt. **Rebuilding can never fix a /storage leftover — fix it live over SSH.** Check /storage FIRST when he reports something old reappearing.

## Live findings 2026-07-16
- **A/B was a DOUBLE swap**: `/storage/.config/emulationstation/es_input.cfg` already has `a=button 1, b=button 0` (SDL standard is a=0/b=1). My compiled `InvertButtons=true` default swapped them AGAIN, cancelling out. Fix = `InvertButtons=false` (written to `/storage/.config/emulationstation/es_settings.cfg`). Needs an ES restart. **VERIFY WITH HIM.**
- **L1/R1 ARE mapped** — es_input.cfg has `leftshoulder=button 4`, `rightshoulder=button 5`, triggers on axes 2/5. My earlier "L1/R1 UNMAPPED" claim came from reading rk3562-joystick.cfg — the wrong file.
- **Battery is honestly configured**: `charge_full_design = 2906000` (2906mAh) = exactly what his capacity report measured. The 4000mAh on the cell label is a lie (an honest 804068 is ~2500mAh). Nothing to fix in the DTB.
- **Charging while ON works** (`ac: Charging, online=1`) — he never claimed otherwise; do not report this as a win. The open ones are OFF/drain/hosting → [[ragnarok-uboot-charge-plan]].
- Perf Manager backing works: `ragnarok-perfmode status` = valhalla; `/storage/.config/ragnarok/{cpu.max,gpu.max,zram.size}` exist.
