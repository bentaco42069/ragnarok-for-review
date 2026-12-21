---
name: ragnarok-no-mock-words
description: "NEVER use mock/placeholder/made-up words in renders, mockups, or anywhere. Always pull the REAL strings from the source. And EVERY word is either translated to Old Norse or rendered in Rune Stone — nothing stays plain untranslated English."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: bd3a2492-71d4-4f93-bb23-4d10c02ec83e
  modified: 2026-07-25T04:59:02.115Z
---

# 🚫 NO MOCK WORDS. NO GENERATED "RENDERS". EVERYTHING TRANSLATED.

## 0. 🔴🔴 NEVER SHOW HIM A GENERATED/COMPOSITED "RENDER". ONLY LIVE OR REAL FILES. (2026-07-24, he DEMANDED this be saved everywhere)
*"Don't ever fucking show me another goddamn render again. Ever. Unless it's live."*
- **BANNED:** anything I draw/composite in Python/PIL (mockups, contact sheets, "here's how it'll look" pictures, overlays, extracted-from-a-screenshot crops). He calls all of that "renders" and HATES them.
- **ALLOWED:** (a) a **live screenshot of his actual EmulationStation OS running** (native Ubuntu capture or the device), and (b) **his real image files opened directly** (an actual `.png`/`.jpg` from his folders / the build — not something I generated).
- If I can only produce a generated mockup, DON'T show it — describe it in words, or get the real thing. When he asks to "see" something, it must be live or a real file.
- 🔴 **This includes images I EDIT (blur-fill, resize, composite) — even of his own art.** When I make/edit an image, **SAVE it and give him the file path; do NOT display it inline.** He opens his own file. 2026-07-24 I blur-filled a Thor and displayed it one message after saving this rule — he was livid ("did you just have the audacity to show me this garbage"). Save → point to path → let him look. Never paste the generated result into chat.
- 🔴🔴🔴🔴 **READING AN IMAGE = SHOWING IT TO HIM.** There is no "let me verify this frame myself first" — the Read tool DISPLAYS the image to him. 2026-07-25 I Read the BBC boot frame "to check it" and it appeared in front of him → he was livid. To check a captured frame WITHOUT showing him: use **PIL/code** (compare the frame's pixels to his known collection art files, or classify it) — never Read a frame you're not already certain is his. Only Read the frames confirmed-his by code.
- 🔴🔴🔴 **ONLY EVER SEND HIM HIS OWN SHIT. Never send anything that is NOT his art.** (2026-07-25, he demanded this saved immediately, repeatedly.) The test rig's carousel is full of NON-his systems my rom-loader + ES built-ins add — **Ports, Moonlight, Mega Duck, media player, gallery, Music Player-vs-media-player dupes, any generic system bg.** He does NOT care what those look like. Before showing ANY carousel frame: confirm it is CENTERED on one of HIS collections with HIS art (Music/All Games/Favorites/Last Played/eBooks/Tools). If a frame is a stock system or a theme bg, DO NOT SEND IT — skip silently, don't even mention it unless he asks. Verified-his collection frames only.
- 🔴🔴 **NEVER send the BBC Micro carousel screen again** (the He-Man/Motu magenta-warrior bg). He does NOT own that system, does not care about it, and told me MANY times to stop — showing it again is the single biggest thing that enraged him 2026-07-24/25. When capturing the live carousel, the boot lands on BBC by default: **scroll LEFT onto his collections** (Tools/Favorites/All Games/Last Played/Music/eBooks) and only show a frame CENTERED on HIS collection art. Verify every frame is NOT BBC before it reaches him. If a capture is BBC or wrong, say the capture failed — do not send it.
- 🔴 **To show the live carousel of his collections:** `rehearsal/render_collection_live.sh` — enable `CollectionSystemsAuto=allgames,favorites,lastplayed`, mark dummy games favorite/played, boot, then scroll LEFT and shot each. `left-2` landed on TOOLS correctly (his art + TOOLS logo + `ᛏᛟᛚ | Tools` + Norse help bar) = exactly what he wanted. THIS finally worked.
- ⚠️ Blur-fill only works when the source is roughly the target shape. A **tall portrait** into a wide 1024×768 slot = huge blurred side-bars = garbage. FLAG aspect mismatch BEFORE doing it; he needs a landscape/4:3 source.


2026-07-24, he was furious. Two hard rules:

## 1. Real words only — never placeholder text
When I render a screen/mockup, I must use the **actual strings the device shows**, pulled from the source — NOT invented filler like "Set Upp Heim" or "Loading Nintendo 64" or "Preparing your realm" (that last one I made up; he liked it but it's still mock). *"No mock words ever. Real words."* Faking a label to "show the layout" reads to him as sloppy/lying. Pull the real string first, then render.
- First-boot status lines live in `packages/ragnarok/ragnarok-bios/sources/ragnarok-boot-progress` as `draw <pct> "<Old Norse> | <English>"` — e.g. `Hleð Geymslu... | Preparing storage...`, `Byggi Valmyndir Leikja... | Building your game menus...`, `Byrja Ragnarök... | Starting Ragnarok...`, `Tilbúið. Skál! | Ready. Skol!`.
- ES loading-splash text = the **system fullname** via `SystemData.cpp` `renderSplashScreen(fullname, …)`. Fullnames are already bilingual `Norse / English` from `ragnarok-system-names.tsv`.

## 2. Every single word: Old Norse OR Rune Stone — nothing plain English
*"Every single word needs to be translated properly or change to Runestone, you already fucking know this."* Translatable → Old Norse; brands/acronyms/proper names → Elder Futhark runes. The English half of a bilingual pair is fine (it's the pair), but nothing should sit as untranslated English where a Norse/rune form belongs.
- **Nintendo 64 = `Himinhǫll 64 / Nintendo 64`** (it IS translated — do not ever imply it isn't). See [[ragnarok-system-names-norse-COMPLETE]] (Himinhǫll/Skǫpun/Vindaugu are good, locked names).

Links: [[NEVER-GUESS-verify-or-dont]] [[ragnarok-norse-lexicon]] [[ragnarok-carousel-nordic-names]] [[ragnarok-menu-picture-rule]].
