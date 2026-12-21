---
name: ragnarok-0803-skyscraper-is-the-scraper
description: "THE scraper answer Cole wanted all along: Skyscraper is ALREADY built into the OS (/usr/local/bin/Skyscraper). It composites the see-through Genesis-style mix from artwork.xml. Cole APPROVED the look. Now wiring every scrape button to it + deleting the internal ES scrapers. Plus: I can grim/drive the device now."
metadata:
  node_type: memory
  type: project
  originSessionId: 60e8fdd7-0a1c-42fa-83f2-f3ad8bdfb658
  modified: 2026-08-03T19:55:59.475Z
---

# 🛰️ SKYSCRAPER IS THE SCRAPER (2026-08-03) — the whole scraper saga's real answer

**I wasted a huge session hand-building a PIL/ImageMagick compositor before finding
Skyscraper was already installed.** It was in his master checklist (#56/#66). Cole said
the word "Skyscraper" hours earlier. READ THE RECORD (checklist) FIRST next time.

## The look Cole wants (APPROVED, locked)
Every scraped game = **see-through Genesis-style mix**: gameplay screenshot in a WINDOW
that fills most of the frame with **thin TRANSPARENT margins on LEFT/RIGHT/UNDERNEATH**
(so the system carousel art shows THROUGH those edges; TOP is flush/opaque), **box art
tucked in the BOTTOM-LEFT corner** (overhanging into the transparent margin), **wheel/logo
in the BOTTOM-RIGHT corner** (see-through). Theme adds: **system name top-right** (theme
element, not in image), **description scrolling over the box on the left** (from gamelist
`<desc>`). 800×600, RGBA with alpha. Why it works: theme scales the image to FILL the
screen (cover); a SOLID image covers everything (wrong), one with see-through edges fills
the same space while the carousel shows through (right). Cole confirmed on SNES Super Mario
World: "This is right... everything I like it."

## Skyscraper facts (verified on device .73)
- Binary `/usr/local/bin/Skyscraper` (not on PATH in ssh non-login shell — use full path).
- Config `/storage/.skyscraper/` : **`artwork.xml`** = the layout template, `config.ini`.
- **Working artwork.xml** (my Ragnarok template) is deployed; see scratchpad `artwork.xml`.
  Layers: `<layer resource="screenshot" width="760" height="548" align="center" valign="top">`
  (thin see-through margins) + `<layer resource="cover" ...gamebox... align="left" valign="bottom">`
  (box bottom-left) + `<layer resource="wheel" ... align="right" valign="bottom">` (logo br).
- **REGION**: default `regionPrios="eu,us,..."` → gave PAL boxes (French/Dutch). FIX:
  `region="us"` in config.ini [main] AND pass `--region us`. Cole caught the PAL box.
- **Requests**: screenscraper module works, **~9800 requests remaining** (NOT the refused
  anonymous wall). Uses devid=muldjord (Skyscraper's own). Fine for real use, resumable.
- **Two passes**: gather (`-s screenscraper --region us`, caches media) then build
  (`-f emulationstation --region us -g <romdir> -o <romdir>/media`). Cache persisted only
  on a clean finish; timeout-kill lost it → scrape a single game via a folder of one symlink.
- **flags**: `unattend,nobrackets` (+`skipexistingcovers` to PROTECT his art).

## Wrapper bugs to bake
- `/usr/bin/ragnarok-scrape` uses `--frontend emulationstation` → **Skyscraper wants `-f`**
  ("Unknown option 'frontend'"). Fix to `-f emulationstation`.
- `/usr/bin/ragnarok-scraper` already routes to ragnarok-scrape (Skyscraper) when sselph
  absent (it is): `exec /usr/bin/ragnarok-scrape "$@"`.

## ✅ WIRING DONE + COLE-VERIFIED: hold-B Scrape → Skyscraper (2026-08-03 late)
The **hold-B game menu "Skrapa / Scrape"** now runs Skyscraper and drops the see-through
mix in — **Cole confirmed it live on SNES (2020 Super Baseball) AND Dreamcast (Crazy Taxi):
"it did what I wanted yay", "looks great".**
- **Single-game wrapper** `/storage/ragnarok-scrape-one <esSystem> <romPath>` (scratchpad
  `ragnarok-scrape-one.sh`): gathers+builds ONE game (US region, template), copies art to
  `<romdir>/media/screenshots/`, MERGES just that game's entry into gamelist.xml (python, safe),
  and writes side-channel `/tmp/rag-scrape.{img,name,desc}` so ES refreshes in-memory metadata
  without a restart. Verified: full desc + image + marquee written.
- **ES patch** (GuiGameOptions.cpp, the "Skrapa / Scrape" entry ~line 396): replaced the
  internal `GuiGameScraper` push with `runSystemCommand("/storage/ragnarok-scrape-one "+shq(sys)+" "+shq(rom))`
  (blocks till done — parent waitpid), then reads the side-channel, `getMetadata().set(image/name/desc)`,
  `ViewController::get()->onFileChanged(game, FILE_METADATA_CHANGED)`. Patchers in scratchpad:
  `scrape_new.cpp` + `patch_gameoptions.py`. Built via **ninja fast-recompile**, deployed via
  `/storage/deploy2.sh` (bind-swap). For BAKE: wrapper → `/usr/bin/ragnarok-scrape-one`, ES call → `/usr/bin/...`.
- ⚠️ **UX**: runSystemCommand blocks the render thread → ES looks FROZEN ~30s then art pops in.
  Cole flagged it. FIX READY (not yet deployed — deploy restarts ES, he was testing): insert
  `mWindow->renderSplashScreen(_("Skrapa / Scraping With Skyscraper..."));` right before the
  runSystemCommand call so a "Scraping..." frame stays up during the block.
- **STILL TO WIRE (Cole wants ALL buttons the same + internal scrapers gone):**
  GuiMenu.cpp:839 `openScraperSettings()` (main-menu Scraper → `new GuiScraperStart`) and
  GuiMetaDataEd.cpp:360 (metadata-editor "Skrapa/Scrape" button → GuiGameScraper). Route both to
  Skyscraper; then hide/delete the internal ScreenScraper/IGDB/TGDB/HfsDB scrapers.
- 🕹️ CONTROL note: game options menu opens with **hold-B** (long-press). rag-key.py now supports
  `hold-<key>` (0.8s). Injected menu nav is FLAKY (overshoots) — Cole's physical controls are the
  reliable test. B=select in menus, A=close/back.

## What Cole ordered (IN PROGRESS — the wiring)
Make Skyscraper the ONLY scraper on EVERY scrape entry point (hold-B game menu Scrape +
main-menu Scraper), delete/hide ES's internal IGDB/ScreenScraper dialog. His hold-B Scrape
currently opens ES's internal C++ scraper (IGDB was checked, not ScreenScraper — wrong).
- Hooks: **GuiGamelistOptions.cpp** (hold-B Scrape entry) + **GuiMenu.cpp** `openScraperSettings()`
  (line ~837; main-menu "Skrapari/Scraper" addEntry ~691).
- Run external cmd from ES: `Utils::Platform::runSystemCommand("/usr/bin/ragnarok-scraper <sys>", "label", mWindow)`
  (pattern used at GuiMenu.cpp:246/752/779). Need a SINGLE-GAME wrapper for hold-B.
- ⛔ NEVER run it on genesis / overwrite his archive art — skip existing.
- Do NOT scrape all 34k now — Cole: "just make the button work, scrape a couple by hand, move on."

## 🎮 I CAN NOW SEE + DRIVE THE DEVICE (huge — use this to verify, stop guessing)
- **See the real screen**: `grim` (Wayland/Sway). `/storage/rag-shot.sh` pulls the Sway env
  from the sway pid and runs grim → real ES frame. `/dev/fb0` is STALE/wrong (boot layer) —
  do NOT use it.
- **Drive it**: `/storage/rag-key.py` = uinput virtual keyboard. Keys: arrows, a=KEY_X,
  **b=KEY_Z = CONFIRM/SELECT** (his ES uses B to confirm, A=back), start=ENTER. Must set
  `swaymsg -s /var/run/0-runtime-dir/sway-ipc.0.sock input type:keyboard xkb_layout us` once
  (new virtual kbd gets wrong layout → letter keys dead until set; arrows work regardless).
- HEIC phone pics: `convert file.heic out.png` (Phone Link now passes HEIC originals).

Links: [[ragnarok-0803-version-scraper-work]] [[ragnarok-scraper-screenscraper-baked]] [[ragnarok-HIS-master-checklist]] [[stay-on-task]]
