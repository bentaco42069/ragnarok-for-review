---
name: ragnarok-onhold-0724
description: "ON HOLD 2026-07-24 night — he ended a brutal marathon session furious. What's DONE/saved vs the PENDING full live tour, and the repeated failure that set him off (kept showing the same BBC carousel screen after he said stop, many times)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-26T00:13:15.561Z
---

# ✅ 7/25 late: THE LIVE TOUR RAN — main menu + all 9 options screens + Tools + inside-Odin captured
Shots in `F:\Files\Ragnarok-GOLD-FINAL-20260725\tour\` (menu-*.png + options-*.png) + phone jpgs queued in his SuperX folder (syncs when he's home — he couldn't view pictures remotely that night; app images + artifact link both failed on his cellular). Menu text-verified bilingual with slashes: UI / Controller&BT / Sound / **Ragnarǫks Reiði** / Collection / Game / Scraper / Updates / System / Quit — **plus a MOONLIGHT GAME STREAMING row at the top the text list missed** (row 0, twice-confirmed by entering it). PENDING HIS EYEBALL of all stored sheets. ES sometimes quits during x-spam backing out — restart `rehearsal/start_es_tools.sh`.

# ⏸️ ON HOLD — 2026-07-24 (he called it, exhausted + livid)

## ✅ DONE & SAVED this session (all persisted, nothing reverted)
- **Version footer** — gold **#FFCE3A**, RAGNAROK both sides (not aurknix), `V.072915061518`; the two fonts MEASURED equal (Valhagreat 1.0× / NorseBold **0.65×**, both 6px) and vertically CENTER-aligned so neither sits lower. In patch `0100-ragnarok-menu-bg.patch` + built GuiMenu.cpp. See [[ragnarok-version-footer]].
- **Splash mapping** — flame first-boot (`ragnarok_logo.h` + `main.c` bilingual status, runes at top 50%, orange side-by-side/slash/black-outline status, bar low); axe/BTOS = ES loading splash, carved NorseBold + orange #E0900A + black outline, real bilingual system names, bar above BT/OS (`Splash.cpp` + `package.mk` sed). See [[ragnarok-menu-picture-rule]].
- **Menu pictures OPAQUE** (opacity 255, no see-through/melding). **Carousel/gamelist help prompts BILINGUAL** (Valmynd|Menu, Leita|Search, Slembi|Random, Velja|Select, Velja|Choose — `package.mk` sed). Both compile clean.
- **Cleaned 56 stale `.bak`/patch backups** so old versions can't resurface.
- **Thor idea CANCELED** by him (image AI only gave portrait; blur-fill garbage). Performance Manager stays normal. Nothing Thor wired.

## ✅ 2026-07-25 SESSION — carousel collections DONE + wired
- **All 8 collection carousels shown LIVE with his art** (Music, Favorites, Tools, Gallery/Skjámyndir, Media Player, eBooks, **All Games**, **Last Played**). Root fix: `CollectionSystemsAuto` must be **`all,favorites,recent`** (I had `allgames,favorites,lastplayed` → only favorites loaded). See [[ragnarok-carousel-asset-resolution]].
- **Distinct controller per collection** (was all the same 8BitDo `default.png`): wired snes/n64/genesis/gba/dreamcast/psx/saturn/gc into `assets/controllers/<slug>.png` in SOURCE theme. His WISH "just wish it was different every time." `wire_carousel.sh`.
- **eBooks blank tile FIXED** — it was the ONLY collection missing a `color_logo/<slug>.jpg`; gave it `library.jpg`. ⚠️ that logo reads English "LIBRARY" not Bøker/eBooks — offered to make a bilingual one, awaiting his word.
- **CHOOSE → `Kjósa | Choose`** (its OWN Old Norse word; was wrongly `Velja` = same as SELECT). He caught it. Real gap: the help-prompt sed in `package.mk` only touched es-app view files — the CAROUSEL's CHOOSE is in **es-core** (`CarouselComponent.cpp` + ComponentList/Tab/Grid + GuiMenu). Added those files to the sed loop AND fixed the word. Mirrored into built source.
- 🔧 **REBUILD PATH gotcha:** `rebuild_es.sh` builds in `rehearsal/es-native` (a CMake build dir) whose `CMAKE_HOME_DIRECTORY` = `build.ROCKNIX-RK356X.aarch64/build/emulationstation-master` (=`$S`). So editing `$S` source THEN `rebuild_es.sh` = correct. **`nohup … &` detach does NOT actually run it (empty log, stale binary) — launch it as a TRACKED background task.** Render binary = `$S/emulationstation`.

## ⏳ PENDING — the thing he ORIGINALLY asked for (NOT delivered)
The **full LIVE tour through Ubuntu** (~40 real screenshots, NOT renders/mockups): the **entire carousel of HIS pictures** (the 6 collections: Music, All Games, Favorites, Last Played, eBooks, Tools), every **main-menu** option highlighted AND **opened into its window** (picture following in), the whole **Performance Manager** (incl. Ride of the Valkyries + Valhalla mode), the **Options** menu + where each leads, and **Tools + Mod Tools** every entry in Old Norse + English.

**Why it kept failing (fix before trying again):**
1. 🔴 **My auto-navigation could NOT reliably open a submenu** — pressing Return/"a" kept CLOSING the menu back to the carousel. So "secondary window" shots were just the carousel. Figure out the real keypress/timing (maybe the menu lost focus; maybe need a genuine mouse click on the row via UIA, not xdotool key).
2. 🔴 **The rehearsal rig only loads a few DUMMY systems (via esn_roms.py) and NO collections** — so his carousel pictures (the 6 collections) aren't even present to capture. Must populate/enable the auto+custom collections in the rig, or this needs the real device.
3. 🔴🔴 **I kept showing him the SAME BBC Micro carousel screen (He-Man/Motu bg) over and over** even though he told me MANY times to stop. That is what enraged him. **NEVER show him that BBC screen (or any repeat) again.** Verify a shot is NEW and CORRECT before showing; if the capture failed, say so — do NOT paste the fallback/carousel.

Reminder rules that were live: [[ragnarok-no-mock-words]] (no renders/generated pics shown — only live captures or his real files; save edited images to a path, don't display), [[NEVER-GUESS-verify-or-dont]].
