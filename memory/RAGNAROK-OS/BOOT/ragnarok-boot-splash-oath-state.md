---
name: ragnarok-boot-splash-oath-state
description: "The Bentacos Ragnarok BT OS boot-splash / greeting-to-the-gamers art (longship + warrior oath + dragon-prow + SKAL). Current best = oath-3-v6.png. Built 8/9 on Cole's liked Canva image; saved durably to E:\\Files\\Ragnarok-Boot-Splash. Two things still need Cole's call: dragon bold-vs-etched, and his GitHub handle for the report line."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-09T20:18:42.488Z
  originSessionId: 336afd17-c52b-4278-9bb1-5db00b81b5b0
---

# Boot-splash / "greeting to the gamers" — state as of 8/9

Purpose: the boot-up greeting shown when the handheld powers on, meant to FILL the ~35s black
boot gap before the EmulationStation double-axe logo. (The boot-splash *technical* question — how
to place it in that gap + never revert — was delivered to Cole for Pro; see
[[ragnarok-boot-blackgap-splash-handoff]].) This memory is the ART piece.

## Files (durable — survive scratchpad clearing)
`E:\Files\Ragnarok-Boot-Splash\`: `oath-3.png` (Cole's LIKED Canva source, 1587x2245),
`oath-3-v4.png` (text-only, clean ship, NO dragon), `oath-3-v6.png` (**CURRENT BEST** — dragon
prow), `oath_v4.py` (text/layout render), `dragon_v5.py` (prow-dragon render).

## Layout (all edits done on his EXACT Canva image; title/ship/waves/SKAL kept)
- Title `BENTACOS RAGNAROK` + `BT OS` (BT OS was enlarged ~1.4x + recolored dim-orange -> bright
  gold). Longship in the middle. `SKAL!` at the bottom — **moved DOWN ~150px** into the empty
  black space so the body text could be bigger without crowding it.
- Body oath: bright bold gold (255,231,150) + soft glow, Courier New Bold ~37px, auto-fit between
  ship-bottom and SKAL. Report line below it (smaller, ~27px).
- **Dragon prow (Cole asked ~5x):** the ship's ORIGINAL spiral prow-head is ERASED (copy clean bg
  over it) and a gold dragon head is seated on the bare post as the SINGLE figurehead, facing
  forward. He kept catching that I was stacking my dragon ON the original (two heads melding) — the
  fix was DELETE the old one first. `dragon_v5.py` erases `(955,770)-(1030,868)` then composites
  the dragon at AX=965 AY=885 DSCALE=0.68.

## OATH WORDING (Cole-approved "warrior" version — VERBATIM, do not paraphrase)
"This operating system was forged with a warrior's love for the game, tempered in freedom, and
dedicated to the absolute autonomy of the player. Here, corporate chains shatter like brittle iron.
From the helm of your longship, you command the tides of emulation across all Nine Realms - your
dragon-prow splitting every wave, no sea uncharted, no shore beyond your reach. Every line of code,
every language, every setting belongs to you and your clan alone. You hold the All-Seeing Eye - no
tongue stays foreign, no secret stays hidden. You are the master of this realm. Welcome to true
sovereign gaming. Raise your horns high."
Report line: "Should any game or any setting ever fail you, send word to the maker on GitHub - no
fault goes unforged." (the "love for the game" open + the All-Seeing-Eye hint are Cole's asks.)

## ⏳ PENDING (need Cole's call — do NOT guess)
1. **Dragon style:** current = BOLD gold silhouette. Offered to redraw ETCHED-thin to match the
   ship's fine linework. HIS call — [[bentaco-art-scene-spec-SACRED]] (his art, his eyes rule).
2. **GitHub handle:** the report line says "on GitHub" with NO real address — needs his exact
   handle/URL dropped in.
Also open (his ask, not started): shrink the hammer on the lightning-Thor image (Thor's Thunderous
Fury art); the forging-on-anvil Thor = **Thor the Calibrator** art [[ragnarok-auto-calibrator]].
