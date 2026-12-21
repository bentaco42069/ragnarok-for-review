---
name: ragnarok-search-raven-concept
description: "THEME IDEA (Cole, 8/4, not yet built): the text-search / game-filter UI themed as one of Odin's ravens (Huginn/Muninn) hunched over an ancient ledger scanning for a name, matches glowing gold. Save the CONCEPT; the AI-provided XML is a generic template that does NOT fit our alekfull-nx theme / keyboard-popup search."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T13:30:17.663Z
---

# 🐦‍⬛📜 Search / filter UI = raven scanning a ledger (concept, unbuilt)

Cole's theme idea for the **text search / game filter**: one of Odin's ravens (Huginn or Muninn) leaning over an open ancient tome, scanning an alphabetized ledger of Norse names, the match (e.g. "BENTACOS RAGNARÖK") glowing bright gold on the parchment. Book sits lower-half, candlelit dark room upper-half; input line centered over the open pages; typed matches glow the same gold luminescent alpha as the carousel gold.

## ⚠️ Reality-check (don't blind-apply the AI blueprint)
- The AI handed a generic XML block (`<view name="screen_filter, search_input">`, `valhalla_great.ttf`, formatVersion 7). **That is NOT how our theme or search work:**
  - Our search UI = the **on-screen keyboard popup**, `es-core/src/guis/GuiTextEditPopupKeyboard.cpp` (already Ragnarök-patched: see-through bg, art-behind, gold title glow). It's a C++ GUI, not a simple theme `<view>`.
  - Our fonts are **Valhagreat (Old Norse) / NorseBold (English)** — not `valhalla_great.ttf` ([[ragnarok-bilingual-scope-and-fonts]]).
  - Placement = the keyboard popup's `ragArt` background hook + title, not a standalone theme view.
- Need the actual **raven asset PNG from Cole** first — he's art director, never invent the art ([[show-assets-before-using]] [[mockups-must-be-verified]]).

## Where it plugs in when we build it
The keyboard popup ALREADY supports a per-open background image (`mRagBg` / `ragArt`, opaque, full-screen behind the keys). The raven-ledger art would ride that hook for the search/filter invocation, with the typed line + gold match glow over the pages. Pairs with the keyboard-selector contrast fix (in progress). [[ragnarok-carousel-description-outline]]
