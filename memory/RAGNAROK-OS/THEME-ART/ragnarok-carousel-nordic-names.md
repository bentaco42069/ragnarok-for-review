---
name: ragnarok-carousel-nordic-names
description: "Bilingual UI: every emulator/system shows 'Nordic name / English name' (slash), and the Jomsborg main menu + SELECT quick menu options show Norse + English too."
metadata:
  helpprompts_2026_07_24: "Carousel/gamelist help prompts were still English-only (MENU/SELECT/SEARCH/RANDOM/CHOOSE) -> made bilingual: Valmynd|Menu, Velja|Select, Leita|Search, Slembi|Random, Velja|Choose. In ViewController.cpp/SystemView.cpp/ISimpleGameListView.cpp, persisted via package.mk sed block (after the Splash.cpp block). Compiles clean."
  node_type: memory
  type: project
  originSessionId: 15f4aa7d-205d-4d82-83ad-a579568a4e39
  modified: 2026-07-25T03:24:09.039Z
---

# 🎠 BILINGUAL UI — Norse + English everywhere (systems, main menu, select menu)

Spec pinned down 2026-07-17 across several messages. Three UI areas, ONE theme:

## 1. Every emulator/system (the whole handheld)

### 🔴 EXACT FORMAT — MEMORIZE THE ORDER: `[NORDIC system name] / [ENGLISH system name]`
**NORDIC IS ALWAYS FIRST. English is SECOND. Slash between them.** He stressed this twice ("put it just like that so you remember") because I keep flipping his stuff. Do NOT write it English-first.
> *"I want like the Nordic name for the system and then a slash and then the English name of the system."*
> *"You forgot to put Nordic system name first — I want you to make sure to do that and then English system name."*

So e.g. `Valhöll / SNES`, `<his-Norse-word> / PS1` — Nordic word, space-slash-space, English system — for every system, everywhere it's named (not just the carousel). (Nordic words are HIS to supply — placeholder only, don't invent, see rules below.)

## 2. The Jomsborg main menu (press START)
> *"all menu items in main menu to also say Viking and English also … if possible."*
Its options already carry his Norse names in PARENTHESES (Mead Hall / Einherjar / Bøker / etc., see [[ragnarok-norse-lexicon]]); he wants English shown alongside too. "if possible" = he knows the ES menu is harder to theme than the carousel.

## 3. The SELECT quick menu — NOT touched yet
> *"Damn we didn't fuck with the select menu."*
Same bilingual treatment owed here too.

## ✅ DONE + RUNES (2026-07-17)
Everything named: 74 systems literal Old Norse, 66 English-only systems → **Elder Futhark runes / English**, 12 brand-fragments inside Norse names runed (MSU→ᛗᛊᚢ, DS→ᛞᛊ, Wii→ᚹᛁᛁ, BBC→ᛒᛒᚲ, DOS→ᛞᛟᛊ, ZX→ᛉᚲᛊ, Fairchild, XP, Z…), tools runed (PortMaster/Drastic/YabaSanshiro/SDL/**ᛖᛗᛗᚲ**=EMMC) with English kept in parens. All in `config/emulators/*.conf` SYSTEM_FULLNAME + MOD_TOOLS filenames + package.mk. **He LOVES the runes.**
- **RUNE FONT:** shipped **Noto Sans Runic** (`packages/ui/emulationstation/sources/fonts/NotoSansRunic-Regular.ttf`) + added `:/NotoSansRunic-Regular.ttf` to ES's `Font.cpp` fallback list (via sed in `pre_build_target`) + cp into resources. Without it, runes = tofu boxes. Numbers can't be runes (Futhark has no numerals) — they stay.
- Transliteration map (Latin→Elder Futhark) + all the apply scripts are in `~/rag-runeify-*.py`. `.bak-runes*` backups on every touched file.

## Rules when I build it (parked TODO — AFTER CPU-2496 lands)
- ⚠️ **Format differs by area:** SYSTEMS = `Norse / English` (slash, per his exact words above). MENU options = his existing PARENTHESES style. Do NOT blindly slash the menu — confirm/match what's already there.
- **Do NOT invent Nordic names.** He has a name for everything; find his list or ask. I already got burned inventing "Sagas"/"Minni" — see [[ragnarok-norse-lexicon]].
- System names live in the EmulationStation theme / systemlist (systemname label). Find where the menu carousel renders its pair and mirror the mechanism.
- Run [[ragnarok-preflight-script]] before delivering. Related: [[ragnarok-romfolder-button]], [[ragnarok-art-inventory]].
