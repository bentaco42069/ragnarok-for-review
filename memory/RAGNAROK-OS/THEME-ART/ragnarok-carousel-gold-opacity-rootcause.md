---
name: ragnarok-carousel-gold-opacity-rootcause
description: "Carousel tiles looked \"orange not bright gold\" = minLogoOpacity 0.5 halving the gold, NOT a wrong color"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T22:09:48.830Z
---

7/27 LIVE debug. Cole: carousel tile words + icons (LIBRARY/MUSIC PLAYER/TOOLS/ALL GAMES/LAST PLAYED) were "way oranger, not bright gold" while clock/date/battery%/calendar were the correct bright gold. He was RIGHT and it was NOT a color value problem.

**Root cause:** the tile ART is natively bright gold already (measured: music.png #FFE13F, auto-allgames #EAC33C — brighter than the target). The carousel dimmed it. `CarouselComponent.cpp` opacity math (lines 509-513):
```
opref = minLogoOpacity(default 0.5) * 255   // UN-selected tile floor
opmax = maxLogoOpacity * 255                 // selected tile
opacity = opref + (opmax-opref)*(1 - |distance|)
```
- Selected tile (distance 0) = opmax. Was maxLogoOpacity 0.50 → dim. Raised to 1.0 → bright.
- UN-selected tiles (distance ≥1) = opref = **minLogoOpacity 0.5** → gold cut to HALF brightness → reads dark orange (#B89239 on screen vs #FFCE3A good).

**Fix (100% hot-patchable, NO rebuild):** in `theme/11/horizontal_details.xml` carousel block set BOTH:
`<minLogoOpacity>1.0</minLogoOpacity>` + `<maxLogoOpacity>1.0</maxLogoOpacity>`.
`minLogoOpacity` IS a parsed theme property (CarouselComponent.cpp:610). Result: all tiles #FBCE46–#FFD345 = bright gold matching the clock. Baked to source.

**Trade:** at opacity 1.0 the tiles are fully opaque (solid colored cards) instead of see-through. Bright gold WON over see-through per his loud, repeated demand. If he wants a hair of see-through back, dial minLogoOpacity to ~0.85 (still bright). The gold selector box still marks the highlighted tile, so no selection ambiguity.

**Method that finally worked (after guessing wrong twice — "fire bleed", "Norse font"):** grim screenshot with `WAYLAND_DISPLAY=wayland-1 XDG_RUNTIME_DIR=/var/run/0-runtime-dir` → PIL "goldest pixel" measure on the frame AND on the native PNGs. STOP THEORIZING, MEASURE. See [[NEVER-GUESS-verify-or-dont]] and [[ragnarok-carousel-code-and-render-verify]]. Tile art gold ≈ #FFE13F/#EAC33C, good UI gold = #FFCE3A. [[ragnarok-statusbar-calendar-SOLVED]]
