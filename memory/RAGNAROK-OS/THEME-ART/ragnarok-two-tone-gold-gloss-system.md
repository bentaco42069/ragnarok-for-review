---
name: ragnarok-two-tone-gold-gloss-system
description: "The \"two-tone shine\" Cole loves = renderGlossyTextCache gradient; how to put it on tiles/icons/menus everywhere"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T23:49:43.235Z
---

7/27 LIVE marathon. Cole's #1 want: the **two-tone metallic gold shine** (pale gold top → deep gold bottom) that he loved on the clock/battery%/date/calendar, applied to EVERYTHING gold. Root: `Font::renderGlossyTextCache` (es-core Font.cpp ~line 623) already existed — top = mix(base,white,0.55), bottom = mix(base,black,0.40). It was ONLY wired into `renderTextCacheEx` (line 515), so only ES `<text>` components (status bar, carousel names) got it. Menus/version (flat `renderTextCache` path) and IMAGES (icons, tile art) never did. "Never truly set up everywhere" — Cole was right.

**The exact two tones (match everywhere):** pale `#FFE9A6` → deep `#8A6E1F` (or mix white .55 / black .40 of the base). Good UI gold base = `#FFCE3A`. Tile art native gold ≈ `#FFE13F`/`#EAC33C`.

**What's DONE (hot-patch, on device + baked to source, NO rebuild):**
- **Tiles:** `rehearsal/gloss_tiles.py` baked the vertical gradient into all 188 `assets/logos/console/*.png` gold pixels. Verified on device (top-vs-bottom ΔR≈80).
- **Status icons:** SVG `<linearGradient>` fills render fine in nanosvg BUT ONLY ON FILLS, **not strokes**. So: ssh-bars (rects) + bluetooth (path) just got a gradient fill + tint changed to `FFFFFF` (so the SVG's own gold shows, not double-tinted). wifi had to be REDRAWN as a filled Material path (strokes went white). battery SVGs (`assets/helpicons/battery=*.svg`) were rotate(90) — `rehearsal/inject_batt.py` un-rotated them (flipped upright, Cole's call) + added vertical gradient. All icon `<color>` set to `FFFFFF`.
- **Selector box:** `rehearsal/gloss_selector.py` glossed `assets/filters/*/selector.png`.
- **% text:** batteryText fontSize hardcoded `0.034` (was ${clkfontsize}=0.026), pos moved to `0.137` (closer to the flipped battery).

**LIVE gold wifi (no rebuild!):** `NetworkIconComponent` IS an ImageComponent that swaps to `art/wifi-<tier>.svg` (1/2/3) on signal. Made those tier SVGs filled gold gradients + kept the `<networkIcon>` element (tint FFFFFF) = live AND gold. Currently all 3 tiers = FULL wifi (TEMP) because detection is broken.

**STATUS BAR = DONE & Cole-approved (7/27 pm), all baked to source:**
- Top-right date/time: fontSize **0.042**, positions date `0.868`, slash divider `0.880`, clock `0.985`→`0.991` (right edge, small corner margin). Divider is a **`/` slash** not `|`. Day-month gap uses a **THIN SPACE (U+2009)** via `ragnarok-datevar.sh` (`TODAY="$(date +%d)${TS}$(date +%b) $(date +%Y)"`, TS=`printf '\xe2\x80\x89'`). Deployed to device `/storage/.config/ragnarok-datevar.sh` — **BAKE this script to its build source too.**
- battery % (batteryText) fontSize **0.037**, pos `0.137` (tucked by the flipped-upright battery).
- To resize/space text later: `rehearsal/measure_dt.py` measures rendered gold-text widths so you place by math not guessing. Right-aligned elements grow LEFT.

**STILL NEEDS ES REBUILD (Font.cpp already patched in build tree, NOT in a patch file yet):**
1. **Menu/version gloss:** patched `Font::renderTextCache` — bright text (luminance>110) routes through `renderGlossyTextCache`; dark text stays flat (readability). Gets the shine onto ALL menus/version/lists.
2. **wifi signal detection:** `NetworkStateWatcher` reads `/proc/net/wireless` which is ALL ZEROS on this driver → misreads strong signal (`iw dev wlan0 link` = -39 dBm, excellent) as tier 1 (shrunk). Fix to read `iw`. Then restore real tier SVGs (partial 1/2/3).

**See-through vs shine TENSION (unsolved):** tiles at minLogoOpacity 0.65 (his see-through "pop-up" look) WASH the baked gloss — see-through and shine fight. Clock pops because it's on the solid dark status bar. His call whether tiles go more opaque (shine) or stay see-through (subtle). [[ragnarok-carousel-gold-opacity-rootcause]] [[ragnarok-statusbar-calendar-SOLVED]]

**"Evil red" TOOLS tile** = the tools system's Artflix background art (red Viking scene) showing through the see-through tile — NOT a card/bug. Fix = swap that background art (his art choice).

Method that works: grim screenshot + PIL "goldest pixel"/band measure. Icons=images can't get text-gloss. STOP THEORIZING, MEASURE. [[NEVER-GUESS-verify-or-dont]]
