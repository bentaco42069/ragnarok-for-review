---
name: ragnarok-gamelist-highlighter-darkness3
description: "APPROVED 8/1: the game-list highlighter = the selected WORD only (NO bar), colored deep bronze-gold 9C6B10 (darkness 3). He hated the bar. Works in game lists AND Tools."
metadata: 
  node_type: memory
  type: project
  originSessionId: d2bc4a71-19ba-4ab7-b95c-2597da401dd8
  modified: 2026-08-01T07:03:53.819Z
---

**The game-list highlighter he approved 8/1 = selected-word color ONLY, no selector bar.** He was furious when I added a selectorImage/selectorColor BAR ("I literally said I didn't wanna fucking bar and you did exactly what I fucking told you not to").

- **The fix = `<selectedColor>` in BOTH textlists (basic + detailed views) of `gamelists11.xml`, changed from the too-light `FFF2B0FF` → `9C6B10FF`** (deep bronze-gold, "darkness 3"). He picked it from a swatch of 3 dark golds — "I like the Dark One, it lets you know exactly what's going on, it's clearly darker than the rest... that's so much better." Confirmed it also works in the **Tools** list.
- **selectorColor / selectorColorEnd stay `00000000` (transparent), NO `<selectorImage>`.** The highlight is the WORD, not a background bar. Do not re-add a bar.
- Theme = `es-theme-alekfull-nx`, live file `/usr/share/themes/es-theme-alekfull-nx/gamelists11.xml` on .73 (bind-mounted; write in place with `cat tmp > file`, never sed -i rename — breaks the bind). Pre-bar backup was `/storage/gamelists11.xml.bak-sel2`.
- selectedColor was the only change; `primaryColor`/`secondaryColor` (`${cgamelisttext}`) and the non-selected game colors were NOT touched (his rule: "do not change the color of the games, I just want the highlighter different"). glowColor stays `000000FF` glowSize 2.
- ✅ **BAKED (8/1):** source `theme/gamelists11.xml` (both textlists) now has `9C6B10FF`; device persists via `/storage/ragnarok-gamelists11.xml` bound in `autostart.sh`. Survives rebuild AND reboot.
- Verification trick used: `/dev/uinput` + `/storage/uinput_key.py` (raw-ctypes virtual keyboard, keys: up103 down108 left105 right106 enter28 esc1) drives ES nav over SSH so I can `grim` a real gamelist — device has no ydotool/wtype/evdev. See [[ragnarok-device-ssh]].
