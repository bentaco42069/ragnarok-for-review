---
name: ragnarok-bilingual-scope-and-fonts
description: "SETTLED 2026-07-21: Valhagreat=Old Norse, bold Norse font=English, EVERYWHERE except individual game titles. And the menu must NOT be see-through."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T04:15:41.859Z
---

# 🔤 THE FONTS — his correction, his words
> *"Incorrect. It is **Valhagreat for Old Norse**, and then **bold Norse font for English**."*

| Line | Font |
|---|---|
| **Old Norse** | **Valhagreat** |
| **English** | **the bold Norse font** |

I previously had this reversed (Stormning-for-Norse / Valhagreat-for-English). **Valhagreat is the OLD NORSE face.** Do not flip it again — [[ragnarok-never-substitute-his-numbers]] covers his design choices, not just numbers.

# 📍 WHERE THE FONTS AND THE NORSE+ENGLISH PAIRING APPLY
> *"those fonts are for everything... that's the main menu, that's the options, that's the carousel, the options inside of tools even, and setup, anywhere"*

**Norse + English, in those two fonts:**
- **Main menu** — yes
- **Options** — yes
- **Carousel** (system names) — yes
- **Tools**, including the options *inside* Tools — yes
- **Setup / anywhere else in the UI** — yes
- **The boot splash** — yes (Norse ABOVE English) → [[ragnarok-splash-handoff-and-font]]

# 🚫 THE ONE EXCEPTION — individual GAME TITLES stay English
> *"anywhere other than inside of where the video games are selected after you click on the emulator. Those can be left alone so they just say English. That's entirely too many fucking games to try to change to say Old Norse and English. That's just no, we don't need to do that."*

**The gamelist — the actual game titles you see after entering a system — stays English only.** Do not translate game names. Do not offer to. This is settled and he was emphatic.

# 🔴 THE MENU MUST NOT BE SEE-THROUGH
> *"I need to not see the carousel in the background like that on the main menu and options. Make sure that is fixed."*

His 7/21 photo showed the main menu washed out with the carousel bleeding through, unreadable. **The menu and options backgrounds must be SOLID.**

Where it is set — `packages/ui/emulationstation/patches/RK356X/0100-ragnarok-menu-bg.patch`:
```
mMenuBg.setOpacity(90);                              // 90 of 255 = ~35%
mRagBg.setOpacity(90);
ragE = (theme->Background.color & 0xFFFFFF00) | 0x5A;       // edge alpha 35%
ragC = (theme->Background.centerColor & 0xFFFFFF00) | 0x00; // CENTRE ALPHA ZERO
mBackground.setEdgeColor(... | 0x66);                       // 40%
```
`ragC ... | 0x00` is a **fully transparent centre** — that is the bleed-through.

## ✅ DONE 2026-07-22 — values made opaque IN SOURCE, needs a build
All changed in `0100-ragnarok-menu-bg.patch`; patch re-validated (**all 655 hunks consistent**); backup at `/home/builder/rehearsal/menu-bg.before-solid`:
- `mMenuBg.setOpacity(90)` → **255**
- `mRagBg.setOpacity(90)` → **255** (both occurrences, lines ~9664 and ~9830)
- `ragE = (...Background.color & 0xFFFFFF00) | 0x5A` → **`| 0xFF`** (lines ~10599, ~10721)
- `ragC = (...centerColor & 0xFFFFFF00) | 0x00` → **`| 0xFF`** (lines ~10600, ~10722)
- `mBackground.setEdgeColor/setCenterColor ... | 0x66` → **`| 0xFF`** (lines ~10332-3)

⚠️ **NOT YET BUILT** — clear the `emulationstation` stamp and rebuild, then LOOK at the result on his device before declaring it right ([[mockups-must-be-verified]]).
⚠️ Left alone deliberately: `mBox.setCenterColor(... | 0x28)` / `setEdgeColor(... | 0x9A)` around line 10235 — that is a different element (a popup box), not the main menu.
⚠️ There are `.bak-seethru` and `.bak-seethru2` backups from 7/19 in that directory — this was fought over before, so read them first, and **verify the rendered result, never a mockup** ([[mockups-must-be-verified]] — PIL silently drops alpha and I showed him solid boxes three times calling them see-through).

# ⬜ OPEN — THE MENU COLOUR HE PICKED IS NOT YET LOCATED
> *"We had picked out a colour for the menus, options and main menu — please look that up."*

**He is certain a colour was chosen for the main menu / options. I could not find it 2026-07-21.** Searched `F:\Files\Ragnarok-FULL-TRANSCRIPT` for hex values and for colour words near "menu"/"options": the ONLY hex anywhere in the archive is the splash gold **`#f2ba52`** (Valhagreat line over `ragnarok-boot.png`) and **`#F3E4C4`**, both from splash work, not the menu.

**So it was almost certainly agreed VISUALLY, in a screenshot.** Look in `F:\Files\Ragnarok-HIS-SCREENSHOTS` (209 images) and sample the pixels of the menu he approved. **DO NOT pick a colour** — [[NEVER-GUESS-verify-or-dont]]: an unconfirmable value is an OPEN ITEM, never a substituted guess. Painting his menu a colour he didn't choose is the same class of error as substituting his numbers.

⚠️ Also spotted while searching: the built splash composites **Stormning on top and Valhagreat underneath** ("Bentaco's Ragnarǫk" over "Bentaco's Ragnarök BT OS", gold `#f2ba52`). That is the OPPOSITE of the font rule he gave on 7/21 (Valhagreat = Old Norse). **The shipped splash may already contradict his rule — confirm with him before changing it.**

# 📸 FIND HIS SCREENSHOT BEFORE PICKING ANY LOOK
> *"If that's about pictures you need to make sure you go back and get the right pictures, because we have every fucking picture — there are so many goddamn pictures."*

**209 of his images live at `F:\Files\Ragnarok-HIS-SCREENSHOTS`** ([[bentaco-his-screenshots]]) — approved UI screens, circled device photos, art refs. **Do not choose an opacity, position, or colour from imagination. Find the screenshot of the menu he approved and match it.** The status bar was settled the same way and is recorded in `F:\Files\Ragnarok-STATUSBAR-DESIGN-LOCKED.txt` + `Ragnarok-Art\ragnarok-statusbar-APPROVED-20260719.png` ([[ragnarok-statusbar-calendar-SOLVED]]).

Likewise **he made a COMPLETE art set himself** ([[ragnarok-art-inventory]]) — check it before ever saying art is missing. When the carousel came up black on 7/21 my first instinct was "the art didn't ship." Wrong: the theme was loading a Chinese stub language file and never looked his art up at all ([[ragnarok-chinese-ui-root-cause]]).

Related: [[ragnarok-norse-lexicon]] (his exact words — never invent one), [[ragnarok-carousel-nordic-names]] (systems use `Norse / English`, menus use `Norse (English)`), [[ragnarok-bilingual-complete]].
