---
name: ragnarok-device-screenshot-grim
description: "HOW to SEE Cole's device screen (.54) — grim over SSH. He gets FURIOUS when I read/analyze XML instead of just LOOKING at the screen he's pointing at. Exact working command + the WAYLAND_DISPLAY gotcha."
metadata: 
  node_type: memory
  type: reference
  originSessionId: e5327669-86fd-48b9-a5c7-52ea16446795
  modified: 2026-08-05T18:17:11.715Z
---

# 📸 LOOK AT HIS SCREEN — grim over SSH to .54 (DO THIS, don't theorize)

When Cole says "look at the screen / look at the fucking highlighter / go look" — **CAPTURE HIS SCREEN and look.** Do NOT grep the theme XML and describe from source — he rages ("you make me sad", "stop acting stupid, you've been on my device all day"). [[actually-look-at-the-data]] [[stop-guessing]].

Device `.54` runs ES on **DRM/KMS under a sway compositor** (service `essway`). So: **no `/dev/fb0`, no `/dev/dri` visible, no wayland socket in the usual `/run/user/0`** — `grim` IS installed at `/usr/bin/grim` but needs the sway wayland env.

## ⚠️ The gotcha that wasted his time twice (8/5)
- `XDG_RUNTIME_DIR=/var/run/0-runtime-dir` (sway's runtime dir).
- **WAYLAND_DISPLAY is NOT in the sway PROCESS's `/proc/PID/environ`** — it came back empty, grim = "failed to create display". Get it from the **socket file in the runtime dir**: `ls /var/run/0-runtime-dir/` → `wayland-1` (+ `sway-ipc.0.sock`). So `WAYLAND_DISPLAY=wayland-1`. (Alt: read the ES client's env — `pgrep -f emulationstation` → `/proc/PID/environ` HAS it.)

## ✅ The command that WORKED (produced 1024x768, 1.4MB PNG)
SSH: key auth DROPS after a device reboot — **password always works**: `sshpass -p ragnarok ssh -o PreferredAuthentications=password -o PubkeyAuthentication=no -o StrictHostKeyChecking=no root@192.168.68.54`. Then on device:
```sh
export XDG_RUNTIME_DIR=/var/run/0-runtime-dir
export WAYLAND_DISPLAY=$(ls "$XDG_RUNTIME_DIR" | grep -E '^wayland-[0-9]+$' | head -1)
grim /storage/rag-shot.png
```
Then `sshpass -p ragnarok scp ...password... root@192.168.68.54:/storage/rag-shot.png /home/builder/` and **Read** the PNG (`\\wsl.localhost\Ubuntu-24.04\home\builder\rag-shot.png`).

## What the 8/5 shot showed (menu highlighter = ALREADY RIGHT, don't touch)
Main menu, NETWORK SETTINGS highlighted = **solid GOLD bar** (the `menuText selectorColor FFCE3AC8` in `theme.xml`, baked). Cole LOVES it. The white `cselector=EBF0F6` var in the bg files is UNUSED (no `${cselector}` consumers) — it is NOT the highlighter, so it can't be the "reverting to white" culprit for menus. See [[ragnarok-0805-backlog-and-reverts]].
