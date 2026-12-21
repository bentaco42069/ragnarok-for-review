---
name: ragnarok-glossy-gold-text
description: "His gold = BRIGHT GLOSSY #6, not flat. Flat gold reads 'dark/dull' to him. GOLD BASE = #FFCE3A. GLOSS = an ES engine change: Font::renderGlossyTextCache lightens each glyph's TOP verts + darkens BOTTOM verts -> metallic sheen on ALL text. Icons = white svg + gold <color> tint (NO gold-on-gold double-multiply, that made them orange/dark). WiFi = arc/radar symbol WITH a dot, not vertical bars."
metadata: 
  node_type: memory
  type: project
  originSessionId: bd3a2492-71d4-4f93-bb23-4d10c02ec83e
  modified: 2026-07-23T03:11:11.289Z
---

# ✨ HIS GOLD = BRIGHT **GLOSSY** #6 (flat gold reads "dark" to him)

He rejected D4AF37 (drab) AND FFD700 (yellow). Picked swatch **#6 = glossy deep metallic**: light cream top → bright gold mid → deep amber bottom. **Flat gold looks DARK/dull to him — the LIGHT-TOP SHEEN is what makes it read bright.** Base gold value = **`#FFCE3A`**.

## 🔧 THE GLOSS = an ENGINE change (the "make what can't work, work" one)
ES text is normally one flat colour. Added **`Font::renderGlossyTextCache(TextCache*)`** in `es-core/src/resources/Font.cpp`: for each glyph quad it lightens the TOP two verts (`mixColors(base,0xFFFFFFFF,0.55)`) and darkens the BOTTOM two (`mixColors(base,0xFF000000,0.40)`), alpha preserved, so the GPU interpolates a metallic sheen per letter. Wired in by changing `renderTextCacheEx`'s final `renderTextCache(cache)` → `renderGlossyTextCache(cache)` (keeps the glow pass). Declared in `Font.h`. `Renderer::mixColors` is **ABGR** format (alpha<<24|blue<<16|green<<8|red). Verified in render: clock/date/help/names all show light-top→deep-bottom sheen.
- **Native rehearsal:** edit the build-tree Font.cpp/.h + `rehearsal/rebuild_es.sh`.
- **DEVICE build:** must be re-applied every build (clean build re-extracts Font.cpp). TODO/DONE: ship as `patches/RK356X/*-glossy-text.patch` OR a `pre_build_target` sed in `ui/emulationstation/package.mk` (same place as the NotoSansRunic fallback).

## 🎨 ICONS — white svg + gold TINT, never gold-on-gold
The status-bar icons were gold-fill SVG **×** gold `<color>` tint = double-multiply → muddy ORANGE / dark. FIX: icon SVGs are **white `#FFFFFF`**, the theme element `<color>FFCE3A</color>` tints them → clean bright gold. (wifi/bluetooth/ssh art + battery=*.svg all white.)

## 📶 WiFi icon = ARC / RADAR symbol WITH a dot
His call: NOT a solid wedge, NOT vertical cellular bars — the classic **radar arcs** radiating out (small→big→bigger→biggest) **with the little dot** at the bottom origin. `theme/art/wifi.svg` = dot (r≈1.5) + 3 concentric arc strokes, white, `stroke-linecap round`.

## ⚠️ KEEP the black outline/glow on NAMES + HELP text (readability)
He called the black glow "black shit" and had me strip it — then the glossy gold **washed out and was UNREADABLE** on bright game art (SNES sky). He told me to put it back. **KEEP `<glowColor>000000</glowColor><glowSize>3</glowSize>` on the carousel system-name elements + helpsystem.** Status-bar clock/date use glowSize 0 (no glow, they sit on their own area). Don't strip the name/help glow again — gold NEEDS the outline over bright box-art. Gloss + black outline together = readable AND shiny.

## Base colour value everywhere = #FFCE3A
All theme gold (cmenutext/clockcolor/carousel names/help/etc.) = FFCE3A; the gloss engine adds the sheen on top. [[ragnarok-statusbar-calendar-SOLVED]] [[ragnarok-menus-COMPLETE-SPEC]]
