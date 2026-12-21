---
name: ragnarok-norse-lexicon
description: "Bentaco's Norse names for the Ragnarok carousel/menus — HIS words, exact. Never invent one."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-07-20T00:00:16.579Z
---

# HIS Norse lexicon. These are HIS words. **NEVER invent a name.**

## 📐 THE PAIRING RULE — Norse and English ALWAYS TOGETHER
**Norse name, then a divider, then English — as ONE label.** Never one on the left edge
and the other pushed to the right edge of the row. This is the same pattern as the status
bar he approved (`11 Jul 2026 | 10:42 AM`) and it is what the package.mk seds already
write: `_("Allir Leikar (All Games)")`.

    Aðalvalmynd | Main Menu          ✅ together
    Aðalvalmynd ............ Main Menu   ❌ split to opposite edges

Applies to **every** paired thing: menu rows, the title, and the footer
(`Bentaco's Ragnarok BT OS | 7-29-15 6-15-18`). He had to tell me this after I split them:
*"They're supposed to be directly next to each other with a line between separating them
… you literally have the format I wanted I already saved and then somehow you still do it
wrong."* **The format was already settled — check here before laying anything out.**

## 🔤 RUNES RENDER LARGER — size them down
Runic glyphs carry a bigger optical size than Latin at the same point size. Set runes
~6pt smaller so `ᛗᚢᛊᛁᚲ` sits level with the Norse names instead of towering over them.

**Format: Nordic name, English in PARENTHESES.** *"I don't need a slash I like the parentheses."* No slash form anywhere.

| Shows | What it is | Where it's set |
|---|---|---|
| **Jomsborg (Main Menu)** | Start menu | ui/emulationstation/package.mk sed → GuiMenu.cpp |
| **Allir Leikar (All Games)** | auto-allgames | sed → CollectionSystemManager.cpp |
| **Eftirlæti (Favorites)** | auto-favorites | sed → CollectionSystemManager.cpp |
| **Síðast Leikit (Last Played)** | auto-lastplayed | sed → CollectionSystemManager.cpp `_("last played")` |
| **Skalds (Music)** | music | `config/emulators/music.conf` SYSTEM_FULLNAME + seds |
| **Bøker (eBooks)** | ebook | `config/emulators/ebook.conf` SYSTEM_FULLNAME |
| **Tól (Tools)** | tools | ui/emulationstation/package.mk `<fullname>` |

## ✅ SETTLED 2026-07-19 — the rule and the one exception

**The rule is LITERAL Old Norse translation for everything.** He has said this many times.

| Shows | Literally | |
|---|---|---|
| **Aðalvalmynd (Main Menu)** | "main choice-list" | changed from Jomsborg 7/19 |
| **Allir Leikar (All Games)** | "all games" | |
| **Eftirlæti (Favorites)** | "favorite" | |
| **Síðast Leikit (Last Played)** | "last played" | |
| **Tól (Tools)** | "tool" | |
| **Skalds (Music)** | the poet-musicians | ⭐ HIS PICK — do NOT "fix" to *Tónlist* |

**Skalds is the one deliberate exception.** Skalds were the poet-musicians who performed in the
hall, so it names the *makers* of the music. He asked me directly whether I agreed; I do.

**Main Menu went literal on 7/19.** He first said *"The last two were the ones I like I chose
those"* (Skalds + Jomsborg), then asked to see the literal option, then: *"Go literal / I like the
one you chose"* → **Aðalvalmynd**. Old Norse has no word for "menu" (not a Viking concept), so this
is built from real roots: *aðal* (main) + *valmynd* (choice-list) = the actual modern Icelandic term.
⚠️ Still open: `JOMSBORG SOAK TEST` in the Performance Manager patch — asked him, not renamed yet.

**Favorites is `Eftirlæti`, not `Eftirlætir` and not `Einherjar`.** Einherjar is a mythology name
(the chosen slain), not a translation — it violates his own literal rule. He typed **Eftirlæti**
himself; when he pushed back on "Eftirlætir" he was correcting my *form*, not rejecting the word.
I misread that as rejection, put Einherjar back, and he caught it. **`Tól` is Tools** — it was
already the built value in `es_systems.cfg` the whole time while I invented two replacements
("Óðins Blezanir", then "Verkfœri"). **Read the built image before renaming anything.**

## 🔄 CHANGED 2026-07-17 — collections went from flavor-names to LITERAL Old Norse
He decided (after seeing both) he wants the **literal meanings**, matching how every system was translated: **All Games → Allir Leikar** (was "Mead Hall"), **Favorites → Eftirlætir** (was "Einherjar"), **Last Played → Síðast Leikit** (was "Siste Split"). Jomsborg stayed (it's an Old Norse place name, his choice). Systems/tools are ALL literal Old Norse too — see [[ragnarok-carousel-nordic-names]].

## The two he gave me late (2026-07-16) — I did NOT have them before
- **Siste Split** — *"means the last one played."* (⚠️ Norwegian for played is **spilt**; he said **Split**. Flagged to him once; **use his spelling unless he says otherwise**.)
- **Bøker** — *"it means books in Nordic but I want the slash, the middle diagonal"* = the **ø** (U+00F8, o-with-stroke). Written UTF-8 (`c3 b8`). Not "Boker".

## ❌ Names I INVENTED and had to rip out — never do this again
**"Sagas"** (eBooks) and **"Minni"** (Last Played). He never said either. He said: *"I fucking got pictures for them and fucking names — do your God damn job and find them."* **He has names for everything. Find them; do not fill gaps yourself.** → [[ragnarok-my-flaws]]

## Also his
- **Skalds says (Music) everywhere** — *"I don't need it to say music and songs."* One label, not two.
- **eBooks not "EBook"/"E"** — *"I changed the name to ebooks."*

## How I lost his names (so it doesn't repeat)
1. I searched **one** project folder — there are several under `~/.claude/projects/`.
2. I printed only `hits[-14:]` of **97** matches — the answer could have been in the 83 I never looked at.
3. My grep for the renames missed them because the seds contain **escaped quotes** (`_(\"Jomsborg...\")`) — I nearly reported the whole lexicon as deleted.
**Search ALL transcript folders, print ALL hits, and match the real text.**

Art (separate from names) → [[ragnarok-art-inventory]]. Carousel names only show because the theme's logo SVGs for his systems are deleted in the theme package (else the logo image wins over the text) → [[ragnarok-os-fixes-applied]].
