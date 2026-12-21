---
name: ragnarok-theme-image-spec
description: "VALIDATED spec (8/6, after correcting Google) for how Cole's ~65 Canva graphic-novel images should be handled. 3 anchor layers + exact params. ⛔ Do NOT paste Google's generic <view name=system> template into es-theme-alekfull-nx — it clobbers the mature theme (revert). APPLY these params to the REAL theme files per-image on Sunday (device+credits)."
metadata:
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-07T04:35:05.189Z
---

# 🖼️ Theme-image handling spec — VALIDATED (correct params for the ~65 Canva images)

Cole was fed Google/Gemini theme advice; I corrected it (it had size 1 1 = distort, fake font `bold_norse.ttf`, wrong gold D4AF37/FFD700, and "all in theme.xml"). Google's REVISED version is now correct and matches the real device. This is the validated spec.

## The 3 anchor layers (use the right one per WHERE the image shows)
- **theme.xml** — ONLY system-view full-bleed backgrounds + carousel logos.
- **Tools gamelist.xml** (`<image>./images/x.png</image>`) — Tools/Rage/Odin's Blessings tile art. ALREADY works.
- **C++ engine (`GuiMsgBox::ragArt`, RAG_VALK_ART)** — popups/consent gates (Ride of the Valkyries). theme.xml CANNOT reach popups. ALREADY works (in `0100-menu-bg.patch`).

## Correct theme.xml params for a system-view background (FIT, not stretch)
- `<maxSize>1 1</maxSize>` (FIT — no distortion; NEVER `<size>1 1</size>` which stretches & cuts off Odin's head), `<pos>0.5 0.5</pos>`, `<origin>0.5 0.5</origin>`, `<tile>false</tile>`, `<delayed>true</delayed>` (async load = smooth 33k-game scroll), `<zIndex>1</zIndex>`.
- Text/icons: `<zIndex>10</zIndex>`+ (never hidden behind art).
- Fonts (REAL): `Valhagreat.ttf` (Old Norse), `NorseBold.ttf` (English bold). NO "bold_norse.ttf".
- Gold (REAL): text `FFE066`, carousel/base `FFCE3A` (RAG_GOLD), icon `FFE9A6`. SOLID, not semi-transparent. Outline `<glowColor>000000FF</glowColor>` `<glowSize>3</glowSize>`.

## ⛔ HOW to apply (Sunday, on device+credits) — do NOT paste the generic template
`es-theme-alekfull-nx` is a mature theme with its own carousel/background/logo layout (24 `<image>` refs). Pasting Google's generic `<view name="system">` block WHOLESALE clobbers it = revert. Instead: open the ACTUAL theme .xml files and, per image (~65), verify/apply the params above WITHIN the existing structure — fit-not-stretch, delayed, zIndex, real fonts/gold. This is part of the [[ragnarok-SUNDAY-full-system-audit-MANDATE]] (theme/UI image pass). See [[ragnarok-never-substitute-his-numbers]] [[bentaco-do-not-implement-google-fixes]] [[no-revert]].
