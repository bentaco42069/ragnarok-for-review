---
name: ragnarok-volume-display
description: "He wants a FADEABLE 1-100 volume OSD in every emulator — NOT volume buttons (he has those). He solved the mechanism himself: set every emulator's audio to system default."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

# THE VOLUME DISPLAY — he has asked THREE times and I never put it in the list

## What he wants — his words, verbatim
> *"I want to see some sort of volume control in all emulators built into OS. I hate when I get into certain games on certain emulators and I don't see any volume in any way"*

> **"No you're not listening. I have volume control on the side of the device — delete that, I don't want that. I want to see a fadeable display that shows one to 100, the level the sound is"**

> *"Did you put in the thing about the volume for me?"* — I hadn't. Then, months later: *"Volume controls over every single goddamn emulator and core"* (2026-07-17)

## 🔴 DO NOT BUILD VOLUME BUTTONS / KEY HANDLING
**He has physical volume keys on the side of the unit.** When I proposed key handling the first time he said *"you're not listening... delete that."* I started to do it AGAIN on 2026-07-17. The ask is the **on-screen display**, nothing else:
- **fadeable**, shows **1–100**, the current sound level
- appears **in every emulator and every core** — his complaint is that it vanishes "in certain games on certain emulators"

## ⚠️ THIS IS UNSOLVED. DO NOT WRITE IT UP AS SOLVED. (I did, on 2026-07-17, and he corrected me twice in a row.)
What actually happened on the R40XX:
- He fixed the volume display **on the MAIN MENU / CAROUSEL only** — by switching the audio setting to **system default**. That is the ONLY place it came back.
- He then **ASKED** me to switch RetroArch + the other emulators to system default *so that it might also show in games*. That was a **request, not a proven fix**.
- **It still did not show up anywhere else.** His words on 2026-07-17: *"And it still didn't show up anywhere like I said in the message."*

## 🚫 SYSTEM-DEFAULT AUDIO UNDER THE EMULATORS = **TRIED. FAILED.** DO NOT RETRY IT.
He set audio to system default **under the other emulators too**, himself, and told me:
> *"Also doing system default in audio under other emulators didn't seem to fix, like I also said to you"* (2026-07-17)
> *"And it still didn't show up anywhere like I said in the message"*

This is not an untested idea — it is a **dead end with evidence**. System default fixed **only the carousel**. It does **nothing** for emulators. Anyone (me) proposing "just set every emulator to system default" is proposing a thing he already did that already failed, and he has now had to say so twice.

## ✅ ROOT CAUSE FOUND 2026-07-17 — it was never audio. It was one missing line.
The chain already existed and was fine: `input_sense` (watches KEY_VOLUMEUP/DOWN) → **`/usr/bin/volume-osd`** (draws a real 1–100 bar, 20 cells) → `mako-notify` → **`mako`** (started by sway, `exec_always mako` in `/usr/share/sway/config.kiosk`).

**The bug:** `mako-notify.cpp` writes `/storage/.config/mako/config`. It set **`layer=overlay` ONLY in the create-new branch** (`if stat() != 0`). If the config already existed it "enforced" just `format`, `font`, `width`, `default-timeout` — **`layer` was NOT in that list.**
- **`/storage` SURVIVES re-imaging** → his unit kept its original config, which had **no `layer` line** → mako fell back to its default **`layer=top`**.
- **`top` paints above the ES carousel but UNDERNEATH a fullscreen emulator.** That is EXACTLY his symptom: *works in the menu, gone in every game.*
- The comment above that block literally explains the /storage trap — and then omits the one key that mattered.

**Fix (both applied):**
1. added `{"layer","overlay"}` (+ `anchor`) to the enforced `want[]` list
2. `makoctl reload` after a config change — mako reads its config ONCE at startup, and sway launches it long before mako-notify runs; without the reload the fix would not take effect until the next reboot.

**This is why "system default audio" never worked and never could have.** Audio was fine the whole time; the bar was being drawn *underneath the game*.

**Earlier evidence from the same hunt (all his):**
> *"I forgot I don't have a volume bar, please fix that. No menu, no game, anywhere."*
> *"I can never see my volume."* · *"I just pressed volume up and down, there's nothing."*
> *"I absolutely used to show — volume up and down. And there was a display that would disappear."*
> *"Everything's working except no volume display."*

## Landmines
- The OSD is a **mako** popup = the same surface as #52 ("terminal modules, mako popups, **volume bar**"); font already 30→44.
- **N7 landmine:** the 32-bit ALSA→pulse plugin must exist in `/usr/lib32` or **32-bit game audio dies**.
- ES holds `hw:0,0` (noted in N7) — check it does not block the mixer.

See [[ragnarok-preflight-script]] (add checks there — do not "verify" this by hand), [[ragnarok-my-flaws]].
