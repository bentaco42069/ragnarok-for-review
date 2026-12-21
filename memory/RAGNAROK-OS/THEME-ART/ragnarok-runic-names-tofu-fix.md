---
name: ragnarok-runic-names-tofu-fix
description: "Carousel system names showed Family-Feud X BOXES (tofu) on the Old Norse/rune side. Root cause: NotoSansRunic missing from ES Font.cpp fallback in the built binary. 54 names use Elder Futhark runes (U+16A0-16FF); Valhagreat has no rune glyphs. Fix = add ':/NotoSansRunic-Regular.ttf' to fallbackFonts. Global fix, one line."
metadata: 
  node_type: memory
  type: project
  originSessionId: 5f5b0161-a056-4471-b8c3-ff6355460754
  modified: 2026-07-23T00:58:25.748Z
---

# 🔤 RUNIC NAMES = FAMILY-FEUD BOXES → fixed 2026-07-22

**His words:** *"the BBC for the name of the device on the north side is absolutely fucked, looks like those X marks from Family Feud instead of letters... looked like that on a couple other places too."* Those X-in-a-box = **tofu** (missing-glyph). 

**Every carousel system name is `<rune Old-Norse> / <English>`** (e.g. `ᛒᛒᚲ Smár / BBC Micro`, `ᚨᛗᛊᛏᚱᚨᛞ ᚲᛈᚲ / Amstrad CPC`). The rune side is Elder Futhark (Unicode Runic block **U+16A0–U+16FF**) — HIS design: untranslatable letters → runes. **54 of 120 fullnames contain runes** (scan: `rehearsal/scan_runes.py`).

## Root cause (NOT the names, NOT the theme)
The carousel name element uses `./fonts/Valhagreat.otf`, which has **no runic glyphs**. ES renders missing glyphs from a global fallback list in `es-core/src/resources/Font.cpp` → `getFallbackFontPaths()`. That list had fontawesome + CJK + Korean + Arabic + Hebrew but **NO runic font** in the built binary → every rune drew as tofu. The fallback applies to ANY font incl. theme fonts (Font.cpp checks "current font + fallback fonts" per glyph), so one line fixes it **everywhere at once** — all 54 names, all views.

## The fix
Add `":/NotoSansRunic-Regular.ttf"` as the FIRST entry of `fallbackFonts` in Font.cpp. The font file already ships (`packages/ui/emulationstation/sources/fonts/NotoSansRunic-Regular.ttf`, copied to `resources/` by package.mk line 80; resolves as `:/NotoSansRunic-Regular.ttf`).
- **Device build:** already wired — `packages/ui/emulationstation/package.mk` **pre_build_target line ~254** seds it in: `s|":/fontawesome-webfont.ttf",|":/NotoSansRunic-Regular.ttf",\n\t\t":/fontawesome-webfont.ttf",|`. Guarded by `! grep -q NotoSansRunic`.
- **Native rehearsal build did NOT have it** (built via cmake, never ran package.mk) → that's why MY renders showed tofu even though the device was fine. Patched the native `build.ROCKNIX-RK356X.aarch64/build/emulationstation-master/es-core/src/resources/Font.cpp` and rebuilt: `rehearsal/rebuild_es.sh` (make in `rehearsal/es-native`, links to `…/emulationstation-master/emulationstation`). After rebuild the runes RENDER — verified `ᛒᛒᚲ Smár | BBC MICRO` shows real runes, no boxes.

## Also checked — no second batch of tofu
`rehearsal/font_coverage.py`: every non-rune special letter in the names (Æ Þ á æ é í ð ó ø ý **Ǫ ǫ**) IS in Valhagreat (the old "ǫ not in Valhagreat" note is stale/was about the splash atlas). So runes were the ONLY tofu source; nothing else to fix.

## Lessons
- **Tofu = missing font glyph, fix the FONT FALLBACK, not the text.** One line, global.
- The **native rehearsal ES can lag the device build** — it's built by cmake and skips package.mk's seds/patches (runic fallback, Neo rename, Asian-purge). If a render looks broken but package.mk has the fix, patch the native `Font.cpp`/tree and `rebuild_es.sh` before believing the device is broken. [[ragnarok-emulation-preflight]] [[NEVER-GUESS-verify-or-dont]] [[ragnarok-menus-COMPLETE-SPEC]]
