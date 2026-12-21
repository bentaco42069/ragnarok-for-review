---
name: bentaco-viking-code-font-valhagreat
description: "Cole's Viking code/terminal font for the Claude Code app. Valhalla Great (family name = 'Valhagreat') is his PREFERRED readable Norse font (his art font); Elder Futhark = the RUNIC ones (unreadable as text). Patched + installed so it works for code. Read before font work."
metadata:
  node_type: memory
  type: project
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-18T22:54:09.205Z
---

Cole wanted a **Viking font in the Claude Code desktop app** → Settings → Appearance → **Code font** (one monospace field for BOTH code and terminal). 2026-08-18.

**His fonts live in `C:\Users\Benta\Pictures\Bentacos Fonts\`:** Valhagreat.otf, NorseBold.otf, Elder-Futhark-NotoSansRunic.ttf, BabelStoneRunicElderFuthark.ttf, BebasNeue-Regular.ttf, Homizio.ttf, seguihis.ttf.

**His ruling (correcting me):** **Elder Futhark = the RUNIC fonts** (turn letters into runes = unreadable). **Valhalla Great = his readable Norse style** — the gold lettering on ALL his art (BENTACOS · RAGNAROK · RETROROK). Do NOT call Valhalla Great "runic." NorseBold ("Norse") is his fuller readable Norse display font.

**Exact family names to type in the Code-font box** (measured from the files, NOT the filename):
- **`Valhagreat`** (Valhagreat.otf) — his preferred.
- **`Norse`** (NorseBold.otf).

**PROBLEM found (actually-look):** original Valhagreat had only 100 glyphs and was **missing `= + - _`** (4 chars all over real code → they'd render as boxes, the exact box bug from his OS). NorseBold has all 443 glyphs incl. those 4.

**FIX (his call — "put them in there"):** patched the 4 glyphs INTO Valhagreat with fontTools (T2CharStringPen), drawn to match the font — math axis ~365 and weight matching its own `<`/`>`, UPM 1000. Script: `…scratchpad\patch_valhagreat.py`. Result **104 glyphs, all 4 present**, outlines/advances verified, re-saves clean. **Original in Pictures left untouched (still 100).**

**INSTALLED per-user (no admin):**
- `%LOCALAPPDATA%\Microsoft\Windows\Fonts\ValhagreatFull.otf` → registered HKCU as "Valhagreat (OpenType)" (family still **Valhagreat**). This is the PATCHED one.
- `%LOCALAPPDATA%\Microsoft\Windows\Fonts\NorseBold.otf` → "Norse Bold" (family **Norse**).
- `fonttools` installed `--user` for the patch.

**TO USE:** type **`Valhagreat`** in Settings → Appearance → Code font. **The app may need a restart to pick up a newly-installed font** (Chromium caches the font list at startup).

**OPEN follow-up Cole flagged (separate issue):** his fonts (esp. Elder Futhark) **won't render in Canva inside Firefox** — worked once or twice for pictures, then reverted and won't come back. He wants his pictures done in Elder Futhark. Fix later. [[ragnarok-font4g-valhagreat-rootcause]] [[bentaco-firefox-browser-pro]]
