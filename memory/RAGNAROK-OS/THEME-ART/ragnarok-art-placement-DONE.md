---
name: ragnarok-art-placement-done
description: "DEFINITIVE art map as of 2026-07-23 — every collection + menu screen has HIS art, wired into the package source tree + snapshotted to F:. Do NOT re-ask what goes where or revert any of it."
metadata: 
  node_type: memory
  type: project
  originSessionId: bd3a2492-71d4-4f93-bb23-4d10c02ec83e
  modified: 2026-07-24T23:01:03.546Z
---

# ✅ ART PLACEMENT — DONE & SAVED

## 🗂️ 2026-07-25 — THE AUTHORITATIVE SOURCE FOLDER (use ONLY this)
His one true source of OS art is now **`C:\Users\Benta\OneDrive\Pictures\Bentacos Ragnarok OS pics\`** — 24 pics, each **labeled by its screen/destination**. **Use ONLY the MAIN Pictures folder / this OS-pics folder — NEVER the `2048X1536` SUBFOLDER** (I pulled UI from the subfolder and it was a wrong crop; he corrected: *"I didn't ask you to go in any folder other than pictures"*). The whole OS was **re-wired from this folder** on 2026-07-25 (`rehearsal/redo_from_osfolder.sh`). The 2048X1536 folder is now just a synced mirror.

### NEW ART he made 2026-07-24/25 (all blur-filled, wired):
- **Emulator** → dwarves forging Mjölnir w/ Odin+Thor (`emulator.jpg`)
- **Controllers** → two warriors clasping forearms (`Controller.jpg`)
- **Sound** → shield-maiden blowing war-horn over village (`sound.jpg`)
- **Network** → orange Yggdrasil, nine realms to the corners (`Network.jpg`) — labels are AI-garbled but it's a dimmed backdrop, fine
- **System Settings** → Norns at the well of fate, Níðhöggr (`System settings.png`)
- **Collections** → dragon on the gold hoard (`Collection.png`)
- **Kodi** → Odin on the high seat w/ ravens (`Kodi.png`)
- **Last Played** → lone warrior on the battlefield (`Last Played.png`)
- **Updates** → longship raiding the coast (`updates.png`)
- **Scraper** → axe-battle in the snow (`Scrapper.png`)
- **Quit** → Viking funeral longship send-off (`quit.png`)
- **Advanced** → the Fenrir/3-wolf shield, high-res (`Advanced settings.png`)  [was the "Fenrir Shield" — now labeled by screen]
- **Games settings** → the Viking Longhouse feast (`Game settings.jpg`)  [was "Viking Longhouse" — now labeled by screen]
- **UI** → the "BT EDITION" crossed-axe emblem poster (`UI.jpg`, portrait — blur-fills with sides)

### FEMALES — Options menu (Valkostir) + Performance modes (redone 2026-07-25, all in the OS-pics folder):
- **Screensaver** → serene woman on a coastal cliff (`Screensaver.jpg`) → `ragnarok-option-bg/screensaver.jpg`
- **User Manual** → `User Manual.jpg` → `ragnarok-option-bg/usermanual.jpg`
- **Plane Mode** → `Plane Mode.jpg` → `ragnarok-option-bg/planemode.jpg`
- **Suspend** → sleeping Valkyrie w/ helmet+shield, Odin+queen watching (`Suspend.jpg`, **I brightened it 1.6x** — original kept as `Suspend-original-dark.jpg`) → `ragnarok-option-bg/suspend.jpg`
- **Shutdown** → Valkyrie throwing open the gates of Valhalla (`Shutdown.jpg`) → `ragnarok-option-bg/shutdown.jpg`
- **Valhalla mode** → `Valhalla mode.png` → `ragnarok-perf-bg/valhalla.png`
- **Ride of the Valkyries** → the flying Valkyrie host charging through the storm (`Ride of the Valkyries.jpg`) → `ragnarok-perf-bg/valkyries.jpg`

## 🔨 Performance Manager got its OWN picture (2026-07-25)
It used to SHARE the Advanced Fenrir-shield (both `iconAdvanced`). He wanted the screen we built to have its own art. Changed the `ragRowArt` slug in `0100-ragnarok-menu-bg.patch` line ~3919 from `"advanced"` → `"performance"`, and wired **`Performance Manager.jpg`** (a king & queen sparring — "training each other for peak performance") → `ragnarok-menu-bg/performance.png`. The two MODES inside still use their own Valkyrie art (perf-bg valhalla/valkyries).

## ✅ 2026-07-25 — WHOLE OS WIRED FROM THE FOLDER, COMPLETE
`rehearsal/redo_all_from_osfolder.sh` wired EVERYTHING from the authoritative folder: 16 menu screens + 6 collections (both styles) + 5 Options females + 2 Perf females + BTOS splash. He said *"all of the pictures are done now."* Full 32-file folder backed up to `F:\Files\Ragnarok-ART-COMPLETE-20260723\OS-pics-folder-backup\`.

Original wired into `packages/ui/...` (ships every build) + snapshotted to `F:\Files\Ragnarok-ART-COMPLETE-20260723\`. **Do not re-ask what goes where. Do not revert. Blur-fill only ([[ragnarok-blur-fill-fit]]).**

---
## (2026-07-23 baseline — superseded where the 07-24/25 art above replaces it)

## CAROUSEL COLLECTIONS (two-font Norse / English names — see [[ragnarok-menu-picture-rule]])
- **Music (Sǫngr)** → dancing skalds, "BENTACOS RAGNAROK" carved tree (`music 1.png`)
- **Tools (Tól)** → shield-maiden at weapons table
- **All Games (Allir Leikar)** → longship FLEET, full color (`All Games.png` 2:52am). Retired the drab sepia sketch — DO NOT bring it back.
- **Favorites (Eftirlæti)** → crowned queen picking her champions (`Favorites.jpg`)
- **Last Played (Síðast Leikit)** → warrior on sunset battlefield
- **eBooks (Bøker)** → 3 shield-maidens reading by fire (`Ebooks 1.jpg`)

## MENU SCREENS (`sources/ragnarok-menu-bg/*.png`, follow highlight into window)
Controllers=arm-wrestlers · Sound=war-horn (`sound.png`; a `Ragnarok-sound-art-fixed` exists UNUSED if he ever wants it) · Network=Yggdrasil Nine Realms · System · UI · Emulator · Quit · Updates · Kodi · Scraper · Collections · Achievements=Retro Arc treasure · **Information=Mímir+Odin+ravens** (`Info.jpg`) · **Input=völva reading runes for king&queen** (`input.jpg`, blood+skulls kept per [[ragnarok-for-his-niece-and-nephew]]) · **Advanced=Fenrir Shield** · **Games settings=Viking Longhouse**

## SPLASH / FALLBACK
Boot splash + menu fallback = his Ragnarok fire art ("Bentaco's Ragnarök BT OS"). Batocera splash is DEAD ([[ragnarok-theme-nx-shipping]]).

## SPLASH SCREENS — both his, interchangeable OS art (2026-07-23)
- **OS boot** = his Ragnarok FIRE art (drawn by `ragnarok-splash` binary — separate program).
- **ES loading splash** = his **BTOS emblem** (`ES Boot Screen.jpg` → blur-filled into `sources/ragnarok-splash/ragnarok-boot.png`, which `DEFAULT_SPLASH_IMAGE` points to). This is BTOS's HOME now — no longer homeless.
- The two boot stages hand off cleanly (the "melding/double-bar" bug was fixed 2026-07-21 in `ragnarok-boot-progress`: it exits the instant ES is up, never repaints the framebuffer).
- **BATOCERA LOGO KILLED**: upstream ES ships `resources/logo.png` = the Batocera joystick logo. Replaced with his fire art + `splash_batocera.svg`/`splash.svg` deleted — made REPRODUCIBLE in `package.mk` (after the ragnarok-boot.png copy line) so a clean build can't bring Batocera back. Fire-art `logo.png` lives in `sources/ragnarok-splash/`.

## BUILD
Full image build kicked off 2026-07-23 ~03:45 (`PROJECT=ROCKNIX DEVICE=RK356X ARCH=aarch64 ./scripts/build_distro`, as the **builder** user — build_distro refuses root). Cleaned emulationstation first so all art/splash/names bake in. Log: `/home/builder/rehearsal/BUILD.log`. Output → `target/Ragnarok-BT-OS-RK356X.aarch64-*.img.gz`.

## STILL OPEN
- Nothing outstanding on art — every one of his 23 pics is placed (BTOS = ES splash was the last).

Related: [[ragnarok-menu-picture-rule]] (the rule I kept forgetting), [[ragnarok-menus-COMPLETE-SPEC]], [[ragnarok-system-names-norse-COMPLETE]].
