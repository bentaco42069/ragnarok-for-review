---
name: ragnarok-only-used-systems
description: "HARD RULE he made me save: only ever show him pictures/renders of systems he ACTUALLY USES. NEVER the BBC Micro (he doesn't have it) or obscure computers (Amstrad CPC, Macintosh, Flash). He's fine seeing renders — the rage is the emulator it's shown on. OCR-confirm the system before any image reaches him."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-25T23:29:14.939Z
---

# 🚫🖼️ ONLY SHOW HIM SYSTEMS HE USES — NEVER BBC MICRO

**He made me save this explicitly (2026-07-25), after I showed him the BBC-Micro carousel 3+ times — twice in one session while "verifying" a controller-opacity render.** "You make me wanna fight you."

**The rule:**
- **NEVER show the BBC Micro** — page, picture, carousel, anything. **He does not have that system.** This is the #1 rage trigger.
- More broadly: **only ever put a picture in front of him of a system he ACTUALLY USES.** Random emulators he doesn't own — **BBC Micro, Amstrad CPC, Macintosh, Flash** and the like (obscure computers the theme happens to carousel to) — annoy the hell out of him, **even when the shot is showing exactly what he asked for.** "even if it is showing me what I asked for it still annoys me that it's on the fucking picture I've asked you not to show me."
- He IS fine seeing renders of the actual work (he loved the see-through controller) — the problem is the *emulator it's slapped on*.

**ALSO — ROTATE the system, never show the same console twice in a row** (2026-07-25): "Next time I wanna see a different emulator, do not show me the same fucking console." Don't keep landing every render on SNES. `render_used.sh` now takes the system as `$1` (e.g. `bash render_used.sh psx`) — pass a DIFFERENT used system each time (psx → genesis → n64 → dreamcast → psp → snes → …).

**How to actually comply (rehearsal renders):**
- Before capturing the carousel, **force it onto a system he USES** (SNES, PSX, Genesis/MegaDrive, N64, PSP, Dreamcast, GBA, NES, GB, arcade…) via `render_used.sh <system>`. The default rehearsal lands on obscure computers alphabetically (Amstrad/BBC) — that's the trap. It also PRUNES the roms to used-only so an unused system physically can't appear.
- **7/25 FINAL USED LIST = 37 SYSTEMS ("I'm definitely in the 30s"), verified against his ACTUAL F:\roms folders + his corrections** (everything Atari/Sega/Nintendo/Neo Geo, CPS 1/2/**3**, + more): `snes nes gba gbc gb genesis megadrive mastersystem gamegear n64 psx dreamcast psp arcade mame neogeo pcengine segacd sega32x atari2600 fbn cps1 cps2 cps3 saturn neocd 3do atari800 atari5200 atari7800 atarijaguar atarilynx nds ngpc pcenginecd snesh tg16` (+`modules`=Tools in the prune keep-list). In `render_used.sh` + `used_popup_sheet.py` (ALIAS neocd→neogeocd for the theme asset). Don't shrink this list from memory — F:\roms is the ground truth.
- **OCR the shot (`tesseract`) and confirm the on-screen system name is a used one BEFORE any image reaches his eyes.** If OCR shows BBC Micro / an obscure computer → DO NOT display it; fix the config and re-render.
- **Never Read/display an unconfirmed screenshot.** OCR/PIL-verify in the terminal first; only SendUserFile once the system is confirmed good.

**Why:** [[ragnarok-my-flaws.md]] [[ragnarok-onhold-0724]] [[bentaco-his-screenshots]] — showing wrong/stale/unused screens is my single most enraging repeatable failure.
