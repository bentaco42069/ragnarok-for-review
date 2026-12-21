---
name: ragnarok-carousel-gold-popups-done
description: "FINAL carousel look he locked 2026-07-25 (\"this is it, save everywhere, erase anything that isn't this\"): the 8 collection POP-UP wordmarks in bright see-through GOLD + glow, each with its own icon, the Norse|English name pair above the tiles, and every tile carrying its word. How it's built and reproduced. DO NOT revert."
metadata:
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-25T22:41:31.511Z
---

# 🏆 THE CAROUSEL LOOK — LOCKED 2026-07-25. "This is exactly it. Erase anything that isn't this."

The big top-left **pop-up wordmark** on each carousel screen = `theme/assets/logos/console/<slug>.png` (pulled by `options/backgrounds/artflix.xml`, the `<image name="console">`, svg-then-png). See [[ragnarok-carousel-asset-resolution]] for the 3-asset system.

## The pop-up wordmark style (all 8 uniform)
- **Bright see-through GOLD #FFCE3A at alpha ~200** (NOT solid — art shows through; he was furious when I made it solid 245: "I said brighter not solid"). Soft dark glow behind at alpha 160 (blur 9) for legibility.
- Font: **NotoSansDisplay-BlackItalic** (heavy italic), stretched 1.18× wide. The stock baked-in wordmark font is NOT installed and NOT NorseBold (verified ~26% match) — could not match it, so ALL collection pop-ups were regenerated in this one font for uniformity.
- Each has a little gold **icon** on the left, LEVELLED to the real letter centre (measure the text's visual ink center `vcen`, put icon center there — do NOT trust the font bbox, it rides high and clips) and pulled in close (gap `cap*0.16`):
  - All Games = **stacked disks** (his existing symbol) · Favorites = **star** · Last Played = **clock** · Gallery = **photo frame** · Library = **open book** · Tools = **twin-gear cog** · Music = **Walkman** · Media = **VHS tape**
- **Tools cog + Music CD-dot are EXTRACTED from the originals, not drawn** — the tile's cog (`cog_mask.png`) and the original music wordmark's CD symbol (`cd_mask.png`) were pulled out and reused so they match exactly (he rejected every hand-drawn version: "that's not the real symbol, stop making one up"). Extractors: `rehearsal/extract_cd.py`, cog extract in `fix_tiles.sh`.
- **Walkman + VHS** carry HIS brand on the label: **BENTACO'S RAGNARÖK** (his own → no trademark issue; he explicitly did NOT want the word "WALKMAN" on it). VHS is scaled 1.3×, movie-style label.
- **CD as the dot on the "i"** in **both** MUSIC and MEDIA (the extracted real CD symbol, solid gold + dark halo so it pops, sitting above the i).

## Names above the tiles (Norse | English pair, gold, black outline, right fonts — he LOVES this)
Custom systems (es_systems.cfg via `ragnarok-system-names.tsv`): **Bókasafn / Library** (ebook), **Sǫngleikari / Music Player** (music), **Myndasafn / Gallery** (imageviewer), **Tól / Tools**, **Miðilsleikari / Media Player** (mplayer). Auto-collections (engine `CollectionSystemManager.cpp` decls, sed'd in emulationstation `package.mk`): **Allir Leikir / All Games**, **Uppáhald / Favorites**, **Síðast Leikit / Last Played**. See [[ragnarok-system-names-norse-COMPLETE]].

## Tiles (`color_logo/<slug>.jpg`) — every one now carries its word
Tools + Last Played tiles were missing their word → added (`fix_tiles.sh`, small ~78px white text below the existing symbol; restore pristine tile from `install_pkg/.../color_logo/` first, it has the original cog). eBooks tile = Library graffiti, Gallery = "gallery", etc.

## HOW IT'S WIRED / REPRODUCED (all in the build source, ships on clean build)
- **Regenerate all 8 pop-ups:** `rehearsal/make_clean_gold.py` (writes straight into the theme's `console/` dir). Tiles: `rehearsal/fix_tiles.sh`.
- **Theme ships via** `ui/themes/es-theme-alekfull-nx/package.mk` → `cp -rf ${PKG_DIR}/theme/*` (PKG_URL="", manual toolchain — NO tarball, local `theme/` dir IS the source of truth; it strips `.bak`).
- Kjós­a/CHOOSE + auto-collection Norse names wired in `ui/emulationstation/package.mk`; the native rehearsal binary was rebuilt (`rehearsal/rebuild_es.sh`, builds `es-native` from the `$S` source → copies to render binary). See [[ragnarok-onhold-0724]].
- **FINAL SNAPSHOT:** `F:\Files\Ragnarok-CAROUSEL-FINAL-20260725\` (8 console wordmarks + 8 tiles + 8 controllers + make_clean_gold.py + masks).

## 🟡 GOLD NOW ON EVERY EMULATOR TOO (2026-07-25) — not just the 8 collections
He said: "every pop up for every emulator needs to be the gold... it's the whole goddamn theme, gold gold gold" (do ALL ~178, in case buyers add their own systems). The collection wordmarks are PNGs; the ~178 emulator pop-ups are the **console `<slug>.svg`** vectors.
- **THE BUG that kept them white:** those SVGs colour their letters with **`style="fill: rgb(255,255,255)"` — white as `rgb()`, NOT hex.** My first recolor only swapped `#hex`, so it sailed past every one and they stayed white ("those pop ups are still white you silly ass"). PIL "gold in upper area" lied — that was tiles, not the logo.
- **FIX = `rehearsal/recolor_console_gold.py`**: replaces `#hex` **AND** `rgba?(...)` → gold `rgb(255,214,66)`, and adds root `fill="#FFD642" opacity="0.55"` (guarded by `data-gold`). Verified at source: `grep "255, 255, 255"` = **0 left**; render pixel-check = 1821 gold / 354 white (was mostly white). See-through 0.55 so art reads behind.
- ✅ SHIPPING: the theme package has PKG_URL="" and `cp -rf ${PKG_DIR}/theme/*` — the local `theme/` dir IS the source, so the recolored `console/*.svg` ship as-is. No build-time recolor needed for assets.
- 🔴 **7/25 — WHITE KEPT SNEAKING BACK (Saturn caught by him). SVGs hide color 4 WAYS:** plain `#hex`, `rgb(255,255,255)`, **NAMED colors (`fill:white` — Saturn +11 others)**, and **PERCENTAGE rgb (`rgb(100%,100%,100%)` — j2me)**. `recolor_console_gold.py` now catches all four (+currentColor/greys).
- 🏆 **THE PERMANENT GATE = `rehearsal/audit_all_popups.py`**: rasterizes pop-ups with ImageMagick and PIXEL-verifies gold-dominant — judge by output pixels, NOT exit code (IM whines rc!=0 on props like moto's `font-style` while still rendering fine). Verified 7/25: **178/178 GOLD**. His order: "check every other emulator about this gold problem, it needs to stop happening" — RUN AFTER ANY RECOLOR/REGEN, grep is not verification. ⚠️ audits `*.svg` — UPDATE IT for the PNG era below.

## 🥇🥇 7/25 LATE — POP-UPS ARE NOW **PNGs** (SVGs RETIRED) + THE BRIGHT RECIPE
- **Why:** SVGs can't carry glow on the device renderer → at any opacity they rendered MUDDY DARK next to the glowing collection PNGs ("why'd you make the dark gold come back"). Fix = `rehearsal/popup_unify_bright.py`: rasterize each console SVG → apply the FULL locked treatment → write `console/<slug>.png`, **move the .svg OUT to `rehearsal/console_svg_orig/`** (theme tries svg first, and backups must live outside the theme — glob-ships-backups trap). Regens read from that backup dir when C has no svgs.
- 🔴🔴 **BRIGHT ≠ SOLID — I've made this exact mistake THREE times now ("you keep fucking doing that").** When he says "brighter," NEVER raise the fill alpha — brightness comes from the GOLD GLOW + the metallic light-core SHEEN; see-through comes from thin fill (~135). Raising alpha to 185-205 = "solid" = rage, every time.
- **THE RECIPES (split by element size, 7/25 late):**
  - **POP-UPS (big: 8 collections + 178 emulators):** darkglow (0,0,0,110)@blur10 + **gold halo as a RING ONLY** (blur6-minus-mask, 255,210,70,175 — a full glow UNDER the letters re-solidifies the thin fill and reads SOLID, his catch "fix the pop up see through it's solid still") + fill (255,214,66,**135** — damn-near see-through) + gentle sheen (255,240,170,80) on MinFilter(5) inner, blur2. In `popup_unify_bright.py`; `make_clean_gold.py` (8 collections) still full-glow at 135/150 — approved look, leave unless he says otherwise.
  - **Game-count line (`systemInfo`):** NorseBold gold `FFCE3AB4` + **solid black outline glowColor 000000FF glowSize 2** (tiny text was unreadable — his call 7/25).
  - **TILES (small letters, 626):** **NO gold halo** — on small text the blurred halo smears into the art and reads ORANGE fuzz (his catch). Crisp: dark outline (0,0,0,130)@blur5 + fill (255,214,66,**215** — thin letters at low alpha physically go orange over warm art; small text needs body to stay GOLD) + sheen from the FULL mask (255,244,185,85)@blur1 (MinFilter erosion deletes thin strokes → no sheen). In `tiles_final_seethrough.py`.
  - **Selector box** `assets/filters/artflix/selector.png` recolored bright #FFCE3A (was muddy 177,150,64 — he spotted it). He approved the box.
- Verified: tile letters G/R 0.73→0.77, p60 147→171. PENDING his eyeball on `pcengine-goldwords.png`.
- Exact see-through/brightness (0.55 opacity / alpha) is **pending his final eyeball** — he wants "damn near see-through but bright as fuck, NOT solid"; do not re-solidify.

Rules that ruled this session: [[ragnarok-no-mock-words]] (only LIVE captures shown — `render_collection_live.sh`, match frames by his background art before Read), and he wanted to SEE EVERY pop-up ("any wonder why I got mad when you kept giving me one") — showing one at a time hides the systemic bugs. Controllers per-collection + see-through were earlier locks. NOT yet built into a flashable .img.gz — that waits for his explicit go ([[never-build-without-asking]]).
