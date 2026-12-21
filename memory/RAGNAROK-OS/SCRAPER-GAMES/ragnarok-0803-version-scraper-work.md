---
name: ragnarok-0803-version-scraper-work
description: "2026-08-03 marathon (after the brick recovery): version footer put on EVERY menu window + Norse shrunk to match English (Cole-confirmed), the REAL scraper bug found+fixed (keyless), scraper image/thumbnail mapping for the Genesis look (pending his re-scrape). Also: the ninja fast-recompile trick. Open UI items listed."
metadata: 
  node_type: memory
  type: project
  originSessionId: fac04a0c-6921-4593-861a-c990a765e7e1
  modified: 2026-08-03T14:01:57.285Z
---

# 🔢🖼️ 2026-08-03 — VERSION FOOTER EVERYWHERE + SCRAPER ACTUALLY FIXED

## ✅ VERSION FOOTER — now on EVERY window, Cole-confirmed size, baked+proven
His gold footer `Ragnarǫk/RAGNAROK (V.072915061518) (Ragnarǫk / RAGNAROK)` was only on the
gamelist views + main menu. He wanted it in **every window opened from Main Menu / Options /
the hold-B game menu, and the Sliders window** — with **his version placed there, NOT resized**,
where the "Til Baka / Back" button was.
- **`GuiSettings::ragApplyBottom`** is the one canonical builder (replaces the button grid with
  the version). New patchers (all in `packages/ui/emulationstation/sources/`, wired in package.mk):
  - **`ragnarok-game-menu-footer.py`** → footer on GuiGamelistOptions (the hold-B game menu; the
    fix-everything §3 mRagHasBg guard had short-circuited it).
  - **`ragnarok-subwindow-footer.py`** → calls ragApplyBottom right after the Back button in the
    `GuiSettings` constructor → **every** settings sub-window gets the version where Back was.
    (Sliders/Performance Manager is a GuiSettings → covered. B/Start still close.)
- **SIZE fix (`ragnarok-version-size.py`)**: English NorseBold **0.65×** (was regressed to 0.92×);
  Old Norse Valhagreat **0.77×** (was full-size → too big). **0.77 = Cole "literally perfect".**
  Method that got it: the strip's 0.84 ratio was wrong to copy blind — he told me to just SHRINK
  the Norse to match the English, in BOTH the left segment and the parenthetical. 0.77 nailed it.
- **PROVEN** via clean rebuild from pristine source → all 4 windows carry ragApplyBottom, sizes
  0.77/0.65, byte-identical to the device binary. Won't revert. (⚠️ the front-of-`ragApplyBottom`
  fonts live in the BUILT GuiSettings.cpp; version-size retunes them there, runs LAST in package.mk.)

## ✅ SCRAPER — the REAL bug (he was right the whole time), now keyless
The login error was **NOT his account** — it's a code bug. `ScreenScraperScraper::getThreadCount`
calls `ssuserInfos.php` (account/quota check) which **403s "Vérifier les identifiants utilisateurs"
whenever there is NO user account** (tested: dev-key-only ALSO 403s there). It returned **-1**, and
`ThreadedScraper::start` turns any negative into a fatal **"AN ERROR OCCURRED"** pop-up + `return`,
so the scrape never reaches `jeuInfos.php` — which **works fine on the dev key alone** (proven:
`success:true`, box-2D returned).
- **FIX `ragnarok-scraper-keyless.py`**: in getThreadCount, the account-check failing is NOT fatal
  → `result="";  return 1;` (one thread on the dev key). Wired in package.mk. Deployed live.
- His personal creds are OUT (`ScreenScraperUser/Pass = ""`) — his Yahoo signup email is LOCKED so
  the account can never validate; keyless dev key is the only path. Do NOT re-add his creds.

## ⏳ SCRAPER IMAGE LAYOUT — pending his re-scrape (do NOT declare done)
He wants EVERY system to look like **Genesis**: gameplay screenshot in the **background** (not
full-screen) + **box art in the left description panel**, each system its own name/logo.
- ROOT: Genesis `<image>` = the **GAMEPLAY** shot (800×600 landscape); the theme's **`md_thumbnail`
  is full-screen** (pos .5 .5, minSize 1 1) = the background, and the panel box comes from the
  `art` extra element. His scrape had put the **box** into `<image>` → box took over the screen.
- Settings set on device (es_settings.cfg): `Scraper=ScreenScraper`, **`ScrapperImageSrc=box-2D`**
  (box → `<image>` → panel), **`ScrapperThumbSrc=ss`** (gameplay screenshot → `<thumbnail>` →
  full-screen bg). HYPOTHESIS — needs him to **re-scrape** + me to grim-verify vs Genesis before
  baking. These es_settings are device-only (/storage); bake into the flash default once confirmed.
- Theme = `es-theme-alekfull-nx/gamelists11.xml`, view "detailed": md_image hidden (line ~134),
  md_thumbnail full-screen (~215), md_video tiny/hidden (~222), `art` extra = panel (~92).

## 🛠️ NINJA FAST-RECOMPILE (huge time saver — use for one-file ES tweaks)
`./scripts/build emulationstation` SKIPS if already built (no recompile). To iterate fast: edit the
BUILT source in `build.ROCKNIX-RK356X.aarch64/build/emulationstation-master/es-app/...`, then
`cd .../emulationstation-master/.aarch64-rocknix-linux-gnu && PATH=.../toolchain/bin:$PATH ninja
emulationstation` (recompiles just the changed file + links to `emulationstation-master/emulationstation`),
scp → `/storage/es-newbuild.new`, `bash /storage/deploy2.sh`. ~1 min vs a full clean rebuild.
Direct build-source edits survive `ninja` but are wiped by a clean rebuild → bake to a patcher once confirmed.

## 📋 OPEN UI ITEMS he flagged today (not yet done)
1. **Overlapping text** in the Scraper menu — the **"Leikir Til Skröpunar / Games To Scrape For"**
   row: long bilingual label collides with its value ("Games Missing Any Media").
2. **Keyboard selector darkens the selected key** so you can't tell which letter you're on until it
   vanishes. Keep the see-through black keyboard; make the SELECTED key readable (not blacked out).
3. **Scrape-progress popup is see-through**, melding into the clock/calendar top-corner — move it to
   the MIDDLE + give it an OUTLINE so it's readable while downloading.

Links: [[ragnarok-version-footer]] [[ragnarok-scraper-screenscraper-baked]] [[stay-in-scope]] [[ragnarok-0803-brick-recovery-state]]
