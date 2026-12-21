---
name: bentaco-android-app-esde-rg406v
description: "RAGNAROK / BTOS as an APP ON ANDROID (his BT OS spec: 'BT OS for HH and APP for PC, ANDR, GS and IOS'). Researched 2026-08-25 on the Anbernic RG406V: it's REAL/doable via ES-DE for Android as the front-end (NOT a from-scratch APK). Only real build item = porting his theme to ES-DE's format. CAPTURE/plan, not built."
metadata:
  node_type: memory
  type: project
  modified: 2026-08-29T23:52:59.550Z
  originSessionId: 65f2f948-efef-46b7-9d64-a76a50f02afb
---

**Cole's question (2026-08-25): "can we switch Ragnarok to Android?"** — the Android version was ALWAYS the plan (BTOS = OS on the HANDHELD, runs as an **APP** on PC/Android/Game Stick/iOS — [[bentaco-os-name-spelling]]). Target device he named = **Anbernic RG406V**. He forwarded an AI "port blueprint" and asked "is this real." He explicitly DROPPED the performance/governor part ("I didn't ask for it").

## 🔨 THOR THE CALIBRATOR — applies to BTOS-on-Android too (Cole: "everything should be everywhere," 2026-08-29) → PC record [[bentaco-retrorok-build-every-setting]] · daemon [[bentaco-pc-hotkey-daemon]] · plan `zany-yawning-bear.md`
Thor's FULL approved plan is BUILT + verified + baked on PC (2026-08-29): per-game calibration at every level — emulator/core failover, RA per-game override + per-core `.opt` + standalone configs + **es_settings** picture/audio, refresh-match + VRR (runtime display-detect), **L8 driver auto-optimize**, TRUE FAST headless-parallel real calibration, `.thorcal` skip-markers, TV-detect background run, and a **no-driver SDL2 hotkey daemon**. The SAME calibration SETTINGS apply on Android; only the MECHANISM differs — on Android the config lives in **ES-DE per-system/per-game settings + each emulator's Android config** (RetroArch-Android, standalone Android emus), and the hotkey layer rides **Android's SDL2 controller input**, NOT ViGEm/HidHide (⛔ NO drivers on ANY platform — players install nothing). Build the settings once (done on PC), apply via the Android mechanism when we reach the Android build.

## 🗄️🎮 PER-GAME DATA PIPELINE + SINGLE OVERLAY — carries to BTOS-as-app on ANDROID / iOS / GAME STICKS (Cole LOCKED 8/29; this doc = the BTOS app-on-Android/GS/iOS record, so it lives here) → full record [[bentaco-per-game-database-and-single-overlay]]
Cole: *"everything should be everywhere."* Same plan applies to the BTOS app on every one of these platforms:
- ORDER: (1) clean duplicate ROM folders FIRST (find what each NEW-roms folder is → delete the duplicate folders; ⛔ never guess, ⛔ never touch master E:\roms, show him first); (2) COMPLETE list of EVERY game (29,519); (3) TWO per-game DBs — **Odin's-Eye POP-UP/on-screen TEXT** backup for the translation bubbles + **Völva secrets/walkthrough**. Cache local (offline).
- ⛔ **ONE overlay, NOT two:** Völva = SETTINGS that turn features ON inside the already-built Odin overlay, each backed by its DB — no second stacked overlay (lag). Blood Eagle = separate desktop theme layer.

## VERDICT — REAL and doable. Double-confirmed (my Google-Pro searches + his forwarded research agree).

**RG406V specs (verified via Google Pro):** Unisoc **T820** (6nm), 8-core (1×A76 2.7 + 3×A76 2.3 + 4×A55 2.1), Mali-G57, **8GB LPDDR4X**, **Android 13**, 128GB UFS 2.2, microSD to 2TB, USB-C 1080p DP-out, WiFi5, BT5.0.

### 1. Front-end = ES-DE (EmulationStation Desktop Edition) for Android — DO NOT build a from-scratch APK
The AI blueprint's whole "write a Java/Kotlin/NDK launcher app" premise = **wasted work** ([[know-the-system-before-you-touch-it]] don't-rebuild-what-exists). ES-DE Android already IS the vehicle: **sets as the Android default Home App** → boots straight into the game menu, console-like (disables quit-to-Android); native ROM scan/scrape; **same `ROMs/<system>/` + `gamelists/` architecture as his handheld/PC EmulationStation** → his library/lists carry over. (ES-DE is PAID — Patreon/Galaxy Store.) Daijishō/Beacon also boot-as-launcher but shallow theming; ES-DE is the only one with a deep custom theme engine. **⚠️ REQUIRES ES-DE v3.0+** — default-Home-launcher support was ADDED in 3.0 (verified 8/25). This reconciles the older [[ragnarok-multidevice-plan]] 8/13 note that said "ES-DE Android CANNOT be a home launcher / use Daijishō" — TRUE pre-3.0, now outdated (newest-info-wins). To launch non-emulator Android apps from inside ES-DE, add the **ES AppLauncher** companion. Daijishō (FREE) stays a valid alt if he'd rather not pay for ES-DE.

### 2. Netplay — his fix ports as CONFIG, no C++ .so (blueprint was WRONG about his own fix)
His Netplay-For-Everyone fix ([[ragnarok-netplay-for-everyone]]) is a **config flip**: `netplay_public_announce=false`, `netplay_nat_traversal=false`, `netplay_use_mitm_server=false` (clean direct-LAN). RetroArch Android reads the same `retroarch.cfg` → set the identical values, confirm on-device. His netplay is **TCP** (not the "raw TCP/UDP .so" the blueprint invented).

### 3. Cross-device saves — verified method
RetroArch Android: set `savefile_directory` / `savestate_directory` to the app's OWN package folder on the microSD — `/storage/<SDID>/Android/data/<pkg>/files/saves` and `/states` (pkgs: `com.retroarch` / `com.retroarch.aarch64` / `com.retroarch.ra32`). An app CAN write its own `/Android/data` folder on SD (scoped-storage-safe). Turn ON **Settings → Saving → Sort Saves/States into Folders by Content Directory.** Card-swappable across Android devices. ⚠️ Uninstalling RetroArch WIPES `/Android/data` (back up first). Wireless PC/handheld sync = Syncthing.

### 4. 🔴 THE ONE REAL BUILD ITEM — his RAGNAROK THEME must be REBUILT for ES-DE (does NOT drop in)
VERIFIED (ES-DE docs + his forwarded research agree): ES-DE **dropped legacy EmulationStation theme loading at v2.2.0**; runs its own modern engine. His `theme.xml` (RetroBat/handheld-ES style) will NOT load. Port checklist: old `<view name="basic/detailed/video">` structs are **deleted**; carousel property names (opacity, size ratios, animation hooks) renamed; elements declared inside a **`<capabilities>`** structure; theme folder needs an **`-es-de` suffix** to be recognized. Two paths: (a) restyle an ES-DE-native theme from ES-DE's built-in theme downloader into the Ragnarok look, or (b) hand-convert the XML to ES-DE's new syntax.

### 5. Performance — OFF the table (Cole cut it), noted for record only
RG406V IS rootable (TheGammaSqueeze T820 bootloader-unlock tool via Unisoc exploit → Magisk patch boot.img; or GammaOS ROM). Stock firmware has a **"High Mode"** quick-settings toggle (governor→performance) but it CANNOT be auto-triggered without root (needs `WRITE_SECURE_SETTINGS`/`MODIFY_PHONE_STATE`; stock daemons force Auto back on boot) → manual tap each cold boot unless rooted. A non-root app also can't `setprop` or set CPU governor. Cole didn't want any of this — don't pursue unless he asks.

## STATUS: research/CAPTURE only — NOT built. Nothing to build until Cole says go; when he does, it's ES-DE + library/saves/netplay carry-over + the theme rebuild. [[ragnarok-multidevice-plan]] [[bentaco-os-name-spelling]] [[ragnarok-netplay-for-everyone]]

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
