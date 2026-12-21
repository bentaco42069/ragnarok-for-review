---
name: ragnarok-carousel-code-and-render-verify
description: "WHERE the carousel name/divider/game-count actually live in the THEME code (not es_systems), and the hard lesson: I 0-byte'd es_systems.cfg and then showed him the ES ERROR SCREEN for many turns because I only OCR'd slivers. ALWAYS OCR the FULL render for the error text before showing. He WANTS a full-system picture montage as QA — it catches exactly this."
metadata:
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-25T22:22:12.133Z
---

# 🎠 Carousel name/divider/game-count = THEME CODE (theme.xml + horizontal_details.xml)

I spent hours thinking the name-above-tiles divider came from `es_systems.cfg`. It does NOT. It's the THEME:
- **`theme.xml`, view `system`** draws the name pair as THREE `<text>` elements:
  - `rag_sysname_norse` — `${system.fullNameNorse}`, font **Valhagreat.otf**, gold `FFCE3A`, pos 0.495 0.655. **LEAVE Valhagreat.**
  - `rag_sysname_div` — the divider. It was literally `<text>|</text>` → **changed to `<text>/</text>`** (his "straight line into a slash"). Font NorseBold.
  - `rag_sysname_en` — `${system.fullNameEnglish}`, font **NorseBold.otf**, gold. **LEAVE NorseBold.**
  - So the name = **Old Norse (Valhagreat) / English (NorseBold)**, two fonts, ONLY the divider changes. ES splits `<fullname>`="Norse / English" into the fullNameNorse/fullNameEnglish tokens.
- **`11/horizontal_details.xml`, `systemInfo`** = the GAME-COUNT line UNDER the logo, inside the tile. Was white OpenSans. → **NorseBold.otf, color `FFCE3AB4` (see-through gold)**. This is what he means by "the games / how many games, bold Norse, gold, see-through."
- The **tile logo/brand itself** = the baked `color_logo/<slug>.jpg` PICTURE. Its font CANNOT be changed in code (it's an image) — he accepted that. Just **recolor it gold + see-through** (`rehearsal/recolor_logo_gold_seethrough.py`, near-white logo → hue-locked #FFD642, tile shows through as brightness). NEVER redraw/overlay text on it ("don't invent shit / did I ask for one system").

# 🔴 HARD LESSON — I 0-byte'd es_systems.cfg and showed the ERROR SCREEN for many turns
- `open(f,"w").write(open(f).read().replace(...))` **truncated es_systems.cfg to 0 bytes** (the `open(w)` fires; if anything hiccups the file is left empty). ES then shows the **"systems configuration file … invalid … VISIT EMULATIONSTATION.ORG"** error screen — NO carousel.
- I kept OCR'ing narrow bands and reading placeholder text, so I **showed him render after render of the ERROR SCREEN** thinking they were the carousel. Enraging and correct: "did you even look at the picture, that's completely broken."
- **RULES:** (1) NEVER edit a file with `open(w).write(open().read())`; read to a var, then write, or use a tmp file. (2) **Before showing ANY render, OCR the WHOLE image and assert the error text ("CONFIGURATION", "EMULATIONSTATION.ORG") is ABSENT.** A sliver OCR is not verification.
- **Restore es_systems.cfg:** `cp esroot/.../es_systems.cfg.bak-prenorse es_systems.cfg` then `apply-norse-names.py es_systems.cfg ragnarok-system-names.tsv` → 120 systems, valid, bilingual.

# 🎚️ 7/25: SELECTED tile see-through = `maxLogoOpacity` (MY engine knob, not stock)
His catch: "I can see through the other ones, I cannot see through the tile that is highlighted" — the engine fades neighbours toward `minLogoOpacity` (0.5) but HARD-LOCKS the selected logo at 0xFF (`CarouselComponent.cpp` opacity math). Added theme knob **`maxLogoOpacity`** via `sources/carousel-max-opacity.py` (in pre_build_target; patches CarouselComponent.h/.cpp + registers FLOAT in BOTH ThemeData.cpp carousel tables — unregistered props are dropped). Theme sets **0.80** in `11/horizontal_details.xml` carousel. Default 1.0 = stock. A/B pixel-diff proved only the selected tile changed. ⚠️ Patch-anchor gotcha: a whitespace-only `\t\t` line sits between opref and the opacity line in pristine source — anchor single lines, then verify with `cat -A`.

# 🏅 The gold-audit gate (his order: "it needs to stop happening")
`rehearsal/audit_all_popups.py` rasterizes all 178 console SVGs and pixel-verifies gold — the ONLY acceptable check after any recolor (grep lies; SVGs hide color as #hex, rgb(), NAMED colors, and rgb(%,%,%)). 178/178 verified 7/25. Judge by output pixels, not IM's exit code.

# 📸 He WANTS full-system picture QA — do it, don't fight it
"Wonder why I want to see all the different emulators in pictures" — because pictures caught the pop-up bugs last night AND this dead config. Without them we'd have flashed a bricked menu. **Render every USED system into a montage** (`rehearsal/render_montage.sh` + `make_montage.py` → `montage/MONTAGE.png`), used-only so never BBC/obscure ([[ragnarok-only-used-systems]]). This is his standing QA request, not nagging.
