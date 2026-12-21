---
name: bentaco-btos-game-stick-log
description: "BTOS-on-Game-Stick platform LOG — the home for BTOS (Bentacos OS) app build notes/decisions on the Game Sticks (GS), one of the platforms Cole ships BTOS to ('BT OS for HH and APP for PC, ANDR, GS and IOS' [[bentaco-os-name-spelling]]). Seeded 2026-08-29 with the LOCKED per-game data pipeline + single-overlay plan (Cole: 'everything should be everywhere' — save it in the game-stick logs too). Game-stick-specific build details TBD."
metadata:
  node_type: memory
  type: project
  originSessionId: 2dd20f5d-0220-4391-907e-735cbcfe3f3c
  modified: 2026-08-29T23:53:26.312Z
---

# 🕹️ BTOS ON THE GAME STICKS — platform log
This is the Game Stick (GS) platform's log for BTOS (Bentacos OS) as an APP. BTOS ships to PC / Android / Game Stick / iOS ([[bentaco-os-name-spelling]] · [[bentaco-android-app-esde-rg406v]]). Game-stick-specific build approach = TBD (not yet researched). Cole told me to save the shared plans HERE too so they're never forgotten when we reach the game sticks.

## 🔨 THOR THE CALIBRATOR — applies to BTOS-on-Game-Sticks too (Cole: "everything should be everywhere," 2026-08-29) → PC record [[bentaco-retrorok-build-every-setting]] · daemon [[bentaco-pc-hotkey-daemon]] · plan `zany-yawning-bear.md`
Thor's FULL approved plan is BUILT + verified + baked on PC (2026-08-29): per-game calibration at every level — emulator/core failover, RA per-game override + per-core `.opt` + standalone configs + **es_settings** picture/audio, refresh-match + VRR (runtime display-detect), **L8 driver auto-optimize**, TRUE FAST headless-parallel real calibration, `.thorcal` skip-markers, TV-detect background run, and a **no-driver SDL2 hotkey daemon**. The SAME calibration SETTINGS apply on the game sticks; only the MECHANISM differs — on a game stick the config lives in that stick's front-end per-system/per-game settings + its emulators' configs, and the hotkey layer rides the stick's **SDL2-style controller input**, NOT ViGEm/HidHide (⛔ NO drivers on ANY platform — players install nothing). Game-stick build approach = still TBD; build the settings once (done on PC), apply via the game-stick mechanism when we reach it.

## 🗄️🎮 PER-GAME DATA PIPELINE + SINGLE OVERLAY — Cole LOCKED 8/29 (applies to game sticks too) → full record [[bentaco-per-game-database-and-single-overlay]]
Cole: *"everything should be everywhere... those are my saved choices."*
- ORDER: (1) clean duplicate ROM folders FIRST (find what each NEW-roms folder is → delete the duplicate folders; ⛔ never guess, ⛔ never touch master E:\roms, show him first); (2) COMPLETE list of EVERY game (29,519); (3) TWO per-game DBs — **Odin's-Eye POP-UP/on-screen TEXT** backup for the translation tracking-bubbles + **Völva secrets/Easter-eggs/walkthrough**. Cache local (offline).
- ⛔ **ONE overlay, NOT two:** Völva = SETTINGS that turn features ON inside the already-built Odin overlay, each backed by its DB — no second stacked overlay (lag). Blood Eagle = separate desktop theme layer.

Related: [[bentaco-per-game-database-and-single-overlay]] · [[bentaco-boobies-volva-of-truth]] · [[bentaco-android-app-esde-rg406v]] · [[ragnarok-everything-universal]]

---

## 🧩 ODIN'S ALL-SEEING EYE — OVERLAY ARCHITECTURE (Cole LOCKED 2026-08-29; ALL PLATFORMS: RETROROK PC / RAGNAROK OS+handheld / BTOS Android / iOS / game sticks)
"Everything everywhere — this is Odin, it's for all systems." Save this so it never has to be re-found.

ONE overlay (Odin's All-Seeing Eye), NOT two. Two INDEPENDENT settings areas control DIFFERENT parts of the single overlay, each backed by its OWN per-game database:
- Odin (OCR / translation) -> pop-up / on-screen TEXT backup DB (prebuilt backup of what each translation bubble says).
- Voelva of Truth (secrets) -> secrets / Easter-eggs / collectibles / walkthrough DB.

WHY TWO AREAS (Cole's use-case logic): they are independent toggles so a player runs ONLY what they need.
- English game / English speaker -> flip Voelva ONLY (secrets, no translation clutter).
- Foreign-language game -> flip BOTH (Odin translation bubbles + Voelva secrets).
- Each area = own toggle + own database; separating them avoids running/lagging features you don't need. This is the REASON it is one overlay with two settings sections, not two overlays.

FIND-ANYWHERE MATCH LAYER (required, both halves of one system): the overlay must IDENTIFY the running game (by title / CRC / hash, regardless of filename or location) to pull the right DB entry -- the SAME TYPE of logic as the ES find-anywhere engine (es-app/src/SystemData.cpp loadFolderData, which sweeps <subfolder>/<system> into each system). The DB = the WHAT; the find/match logic = HOW it knows which entry. Build BOTH.

(Full record: memory bentaco-per-game-database-and-single-overlay.md + bentaco-boobies-volva-of-truth.md.)
