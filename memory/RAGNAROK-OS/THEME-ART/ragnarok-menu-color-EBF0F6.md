---
name: ragnarok-menu-color-ebf0f6
description: "THE menu colour, sampled from his approved image 2026-07-22: selection bar EBF0F6 solid, selected text 12161C. The theme was shipping stock blue 0099c7. Set via cselector/cselectorend/cselected."
metadata: 
  node_type: memory
  type: project
  originSessionId: 5f0957d3-31d1-43e7-8a8b-d9bb8423d4d4
  modified: 2026-07-22T05:32:46.039Z
---

# 🎨 THE MENU COLOUR = `EBF0F6`. Found by SAMPLING, never guessed.

**The theme was shipping the stock ARTFLIX blue.** `<cselector>0099c7</cselector>` → gradient to `30508b00`, with `<cselected>FFFFFF</cselected>` white text. His approved design is nothing like it.

## Measured out of `C:\Users\Benta\Pictures\Ragnarok-Version-Final.png`
| Element | Value | How it was measured |
|---|---|---|
| **Selection bar** | **`EBF0F6`** | 100% uniform across the whole row — **solid, NOT a gradient** |
| **Selected row text** | **`12161C`** | darkest 400 px inside the bar |
| Unselected row text | `EFEBE1` | brightest 400 px of a normal row |
| Footer gold | `D3B368` avg / `E8C470` brightest | warm-pixel average |
| Bar geometry | 43 px tall, **x=0..1023, zero inset** | matches `mRagBarInset = 0.0f` |

**The sampling method is PROVEN sound:** the ES patch already contains `0xE8C470FF` and `0xF2EEE4FF` — exactly the footer gold and body text I pulled out of the PNG. The picture renders the build's real values, so a colour that is in the picture but NOT in the tree (like `EBF0F6`, which appeared **zero** times) is a genuine missing setting, not an artifact.

## Where it is set — ONE place per style, not in the ES patch
`packages/ui/themes/es-theme-alekfull-nx/theme/options/backgrounds/{artflix,alekfull}.xml`
```
<cselector>EBF0F6</cselector>       <!-- was 0099c7 -->
<cselectorend>EBF0F6</cselectorend> <!-- was 30508b00; SAME value keeps the bar SOLID -->
<cselected>12161C</cselected>       <!-- was FFFFFF -->
```
`theme.xml` wires them in as `${cselector}` / `${cselectorend}` / `${cselected}` under `<menuText name="menutext">`.

## ⚠️ `cselected` MUST change with `cselector`
White text on a near-white bar is invisible. Changing the bar alone would have made the highlighted row unreadable — a "fix" that looks worse than the bug.

## Do NOT touch `cselectedtext` in `gamelists11.xml`
That is the **gamelist** selected-text colour, a different surface that was never sampled. Only the menu was measured, so only the menu was changed.

Same file also carries the gold status bar → [[ragnarok-statusbar-calendar-SOLVED]]. Method → [[mockups-must-be-verified]], [[NEVER-GUESS-verify-or-dont]].
