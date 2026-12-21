---
name: bentaco-ragnaroks-rage-plaque-runes
description: "The OS name is carved in gold Elder Futhark RUNES onto the blank sign in Cole's \"Ragnarok's rage 2.png\" art — two versions (handheld + PC). Cole approved both 8/12. Where the files + the remake script live, and the exact runes/quad."
metadata: 
  node_type: memory
  type: project
  originSessionId: 91b8ceaa-b0f9-43cf-8c4d-c7477e4770b1
  modified: 2026-08-12T22:07:50.344Z
---

Cole upgraded his art "Ragnarok's rage 2.png" (fire giant + dragon-on-pillar + a wide BLANK stone sign) and had me carve his **OS name** onto the sign — the way every OS art piece carries the OS name [[know-my-os-identity]] [[bentaco-art-scene-spec-SACRED]]. Branding on his art = **RUNES only**, NOT bilingual (bilingual goes ONE place, not everywhere). AI generators garble runes → I add them myself in PIL with `seguihis.ttf` [[bentaco-app-icons-rune-fix]].

**Two versions, both APPROVED by Cole 8/12** ("those are perfect for now"). Line 1 = BENTACOS on both; line 2 differs:
- **Handheld:** `Ragnaroks rage 2 - Bentacos Ragnarok.png` — line 2 = RAGNAROK.
- **PC:** `Ragnaroks rage 2 - Bentacos Retrorok.png` — line 2 = RETROROK.

He said "just save them, we can fix them later if we want" — so these are the accepted-for-now finals; minor tweaks OK later if he asks.

**Where everything lives (baked):**
- Finals live in his real Pictures (`C:\Users\Benta\Pictures\...`) AND snapshot-copied to **`E:\Files\RagnarokArt\`** (his stuff → E:, never Users except real Pictures [[bentaco-never-in-users-or-onedrive]]).
- Remake script: **`E:\Files\RagnarokArt\carve_runes.py`** (glyph-by-glyph, every rune center-aligned on one row line — this was the fix for the S/O riding high). Original source art NEVER touched; it works on copies.

**Exact runes (verified, match his boot splash):**
- BENTACOS = `\u16D2\u16D6\u16BE\u16CF\u16A8\u16B2\u16DF\u16CA` (ᛒᛖᚾᛏᚨᚲᛟᛊ)
- RAGNAROK = `\u16B1\u16A8\u16B7\u16BE\u16A8\u16B1\u16DF\u16B2` (ᚱᚨᚷᚾᚨᚱᛟᚲ)
- RETROROK = `\u16B1\u16D6\u16CF\u16B1\u16DF\u16B1\u16DF\u16B2` (ᚱᛖᛏᚱᛟᚱᛟᚲ)

**Method (in the script):** sign quad `SIGN=[(258,498),(482,491),(487,651),(255,645)]` (TL,TR,BR,BL) on the 1185×896 image; render at 3× on a transparent canvas, gold vertical gradient (240,205,110)→(150,110,40), dark blurred drop-shadow for carved depth, then 8-coeff PERSPECTIVE warp onto an inset of the quad, alpha-composite over a copy. `_draw_line_centered()` centers each glyph's ink bbox on one common row-center → all runes level (fixed Cole's note "move the E/S and the fish down").

Cole's process AFTER the art: re-read Thor (`thor_calibrate.py` + JSONs) start-to-finish, diff what changed, build a full Google Pro question with ALL Thor code + every named part of the handheld OS, then convert Thor to the handheld.
