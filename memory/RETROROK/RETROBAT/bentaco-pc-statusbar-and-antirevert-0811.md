---
name: bentaco-pc-statusbar-and-antirevert-0811
description: 8/11 PC RetroBat status-bar icons FIXED + anti-revert LOCKED; bilingual-desc is a DATA problem
metadata: 
  node_type: memory
  type: project
  originSessionId: e6083e7c-f698-4c40-ae79-6feb9a44ca04
  modified: 2026-08-11T07:44:43.086Z
---

**8/11 PC RetroBat — status bar icons DONE (Cole happy), anti-revert LOCKED, bilingual-desc diagnosed.**

## STATUS BAR ICONS — FIXED + confirmed by Cole
Root cause (verified in ES source, exactly as Cole said — it was in EmulationStation, NOT the theme):
the PC RetroBat ES fork's `sElementMap` (ThemeData.cpp) has NO `networkIcon`/`batteryIcon`/`batteryText`
element TYPES — only as child props of the `batteryIndicator`/`controllerActivity` clump. The theme was
copied from the OS fork (which DOES have those types), so the engine silently dropped them → WiFi/battery/%
vanished. BT+SSH survived because they use the real `<image>` type. My earlier `<batteryIndicator>` clump
edit = the "lame grouped icons" Cole rejected.

Fix (all baked to patchers in `C:\es-build\patches\`):
- `ragnarok-battery-only-no-wifi.py` — strips the forced NETWORK weld in BatteryIndicatorComponent::init
  (lines that add ActivityView::NETWORK when :/network.svg exists) so batteryIndicator draws battery + live %
  ONLY (no clump).
- `ragnarok-battery-icon-truecolor.py` — ControllerActivityComponent::renderTexture draws battery image with
  `0xFFFFFFFF` (white identity) instead of mColorShift, so the battery SVG's OWN gold gradient shows. The %
  TEXT still uses mColorShift so it stays gold. (renderTexture MULTIPLIES texture*color; gold tint was
  double-golding the already-gold SVG = "wrong color".)
- theme.xml `<view name="screen">`: WiFi = `<image name="wifi_icon">` (was invalid `<networkIcon>` type),
  removed dead `<batteryIcon>`/`<batteryText>`, `<batteryIndicator>` visible + positioned at battery slot,
  color `FFE066`. Icon sizes bumped (wifi/ssh maxSize 0.055, bt 0.050, battery size 0.17x0.045).
- es_settings.cfg: `ShowBattery=text` (REQUIRED — battery bails if empty; values: ""=no, icon, text=icon+%).
- Gold: art SVGs (art/wifi.svg, ssh-bars.svg, bluetooth.svg) + battery SVGs all use gradient `#FFE066`->`#FFE9A6`;
  clockcolor=FFE066 (in options/backgrounds/alekfull.xml + artflix.xml).
Order left->right: WiFi . Bluetooth . SSH bars . battery . battery% . Battery+% LIVE (SDL_power).
OPEN: WiFi/BT/SSH are STATIC (live tiers/ssh-state needs Windows detection code, not the Linux /proc patchers).
Battery color "pretty good" — Cole wants a fine-tune pass later with other color fixes.

## ANTI-REVERT — LOCKED (3 layers). See [[ragnarok-blackbar-folderart-BAKED]] (OS: only patchers survive clean build)
The PC's real revert vector was **50 UNCOMMITTED git-modified files** in `C:\es-build\es-stable` (git checkout = total wipe).
1. Committed patched source: `430ceac` (+`.gitattributes * -text` to stop CRLF mangling on checkout). git checkout now RESTORES the fixes.
2. `C:\RetroBat\_Ragnarok-Restore\` = emulationstation.exe + theme.xml + es_settings.cfg + patches\ + `Restore-Ragnarok.bat` (one-click: kill, copy back, relaunch) + README (lists revert vectors: RetroBat/ES update, theme re-download, retrobat.ini ResetConfigMode).
3. All 39 patchers in `C:\es-build\patches\`. OS apply ORDER captured from OS `package.mk` (apply-glossy-text, ssh-live-icon, slash-divider, ogonek, show-ai-translation, version-canon, viewoptions-art, bilingual-desc, window-glue, helpbar-pairs/fit, main-menu-fix, inline-header, fix-everything, folder-art, footers, version-size, scraper-keyless/mainmenu, scrape-notify, infopopup-center, keyboard-selector, font-fallback, popup-translucent, remove-mainmenu-rage, battery-in-sliders, performance-sliders, rage-tier-consent, menu-moves, gold-outline, fix-help-4x3, wifi-signal-tiers, carousel-max-opacity). apply-all script for from-stock rebuild = DEFERRED (needs audit of which apply cleanly to PC fork; blind apply risks injecting Linux-only patchers like ssh-live-icon).

## BILINGUAL DESCRIPTIONS — it's a DATA problem, not code
`ragnarok-bilingual-desc.py` IS applied to PC (setRagBilingual in TextComponent.cpp + DetailedContainer.cpp).
It only renders two-font when `<desc>` contains `" / "` (Norse / English). PC gamelists have ~0.3% bilingual
descs (snes 4/1562, nes 11/2372, gba 6/1764). So descriptions show English-only because the DATA isn't bilingual.
VERIFIED (OS source): there is NO auto-translation of game descriptions. The OS's bilingual descs are HAND-AUTHORED
Old-Norse/English in `.../ROCKNIX/packages/misc/modules/sources/gamelist.xml` — the RAGNARÖK TOOLS/modules menu ONLY
(file browser, translator, auto-calibrator, emulator GUIs). Old Norse isn't a scraper language, so scraper never
made them. GAME descriptions are English on OS too. So "bilingual game descriptions" = NOT a real OS feature; only
tool/module descs are hand-written bilingual. Scraper crash is SEPARATE (not desc-related). [[bentaco-pc-retrobat-0810-fixes]]

## BILINGUAL TITLES — verified (8/11)
System names show bilingual when es_systems.cfg `<fullname>` contains " / " (via apply-norse-names + tsv). PC: 69/246
fullnames bilingual; of Cole's 33 populated systems only `ports` + `snesh` were English-only. Two-FONT split
(`fullNameNorse`/`fullNameEnglish`, OS patch `0101-ragnarok-carousel-name-split.patch` on SystemData.cpp) is NOT
applied on PC (count 0) — PC shows the "Norse / English" string in one font. tsv has `Tools => Tól / Tools`.

## SYSTEM-LIST AUDIT + CLEANUP (8/11) — done
- Games ARE copied: `C:\RetroBat\roms\<sys>` counts MATCH E:\roms master (snes 939 .zip, atari800 5476, mame 7748). Earlier "0 files" = bad find, IGNORE.
- E:\roms=HUMAN names ("Sega Genesis"), C:=batocera CODES ("megadrive") — NEVER compare literally. Map: Genesis=megadrive, Sony-PSX=psx, arcade=mame, SNK-NEO GEO=neogeo, turbo grafx-16=pcengine, Sega Sega CD=megacd, SNES Hacks=snesh.
- All 36 systems show. REMOVED (RetroBat bundled, not his) → `C:\RetroBat\_removed-not-mine\` (reversible): halflife, sonic-mania, ports, steam, windows. es_settings CollectionSystemsAuto now `all,arcade,favorites,recent` (dropped lightgun,vertical). Restore backup refreshed.

## OPEN CAROUSEL/ART/POPUP REPLICATION (Cole 8/11) — "it's ALL on the OS, REPLICATE don't reinvent"
Cole wants his FULL OS carousel: special tiles + pop-ups + descriptions + names + art, exactly like the OS.
CAROUSEL WIRING VERIFIED (PC theme es-theme-alekfull-nx):
- tile logo = `options/logosets/color.xml` → `assets/logos/color_logo/${system.theme}.jpg` (fallback default.png).
- background = `options/backgrounds/{alekfull,artflix}.xml` → `assets/backgrounds/{Alekfull,Artflix}/${system}.jpg`.
- per-system = `systems/${system.theme}.xml` (from `_template.xml`); LABEL above tile = es_systems.cfg `<fullname>`.
- his custom tiles = `ragnarok-art/*` (PC copy IDENTICAL to OS: auto-allgames/auto-favorites/auto-lastplayed/carousel-bg/ebook/imageviewer/mplayer/music/tools .png).
SPECIAL TILES Cole wants (all exist on OS): Tools, All Games, Favorites, Library(=ebook), Emulators, Gallery(=imageviewer/screenshots), Media Player(=mplayer), Music(=music), Last Played(=auto-lastplayed).
BILINGUAL NAMES (verified OS tsv): Tools=`Tól / Tools` · Gallery/Screenshots=`Myndasafn / Gallery` · Media Player=`Miðilsleikari / Media Player` · Music=`Skalds / Music` · Ports=`Flutningar / Ports`. (need: All Games/Favorites/Last Played/Library/Emulators names — grep OS tsv more.)
COLE'S FIXED ART (use these, faces/hammer fixed) in `C:\Users\Benta\Pictures\`: `Library Pic 2.jpg` (library/ebook), `Emulators pic 2.jpg` (emulators, Thor's hammer fixed). Tools art = OS `misc/modules/sources/images/tools-shieldmaiden.jpg`.
POP-UPS (the console-wordmark pop-up Cole keeps asking for) = OS theme `regen_console_popups.py`: rasterizes wordmark SVGs + adds gold outline/glow recipe (black shadow, black outline, edge 255,225,120, fill 255,214,66, inner 255,240,170) → writes `theme/assets/logos/console/<system>.png`. COLLECTION list in script: tools,music,mplayer,auto-allgames,auto-favorites,auto-lastplayed,ebook,imageviewer. PORT this script to PC theme + run it.
- `retrobat` system IS Cole's Tools tile: set `<fullname>`→`Tól / Tools` (persist: `C:\RetroBat\system\scripts\ragnarok-system-names.tsv` + es_systems.cfg LIVE `.../. emulationstation/es_systems.cfg` AND TEMPLATE `C:\RetroBat\system\templates\emulationstation\es_systems.cfg`), tile art→tools-shieldmaiden.
- ARCADE double-listing: arcade collection groups mame/cps/neogeo/fbneo AND they show individually. Keep ONE (research OS group-hide setting).
- ⭐ MENU ART everywhere (Main/B/Options/Tools) = OS menu-bg/option-bg/valkyries/emblems/buttons via OS package.mk cp lines + menu-art patchers. ART SACRED: HIS files, SHOW first. [[ragnarok-art-inventory]] [[ragnarok-theme-nx-shipping]]

## DONE later 8/11 (all confirmed by Cole unless noted):
- POP-UPS ✅ — the console-wordmark pop-up was an `<image name="console">` only in `artflix.xml`; Cole's default Alekfull style (`options/backgrounds/alekfull.xml`) lacked it. Added a `<view name="system">` console block to alekfull.xml (pos 0.07 0.25, opacity 0.8). Cole: "Hell yeah." (pop sits a bit low — cosmetic, deferred.)
- BILINGUAL GAME DESCRIPTIONS ✅ — quality Norse was in the DEAD `lang/en_GB.xml` (config.xml loads ONLY `lang/en.xml`). Merged en_GB's 23 bilingual entries into en.xml + gap-filled 15 via `ragnarok-bilingual-system-desc.py`. 45 bilingual entries now. Cole confirmed "descriptions are there."
- TOOLS TILE ✅ — retrobat system: `<theme>retrobat</theme>`→`tools` (shows tools shieldmaiden art) + `<fullname>`=`Tól / Tools`. Live+template es_systems + tsv.
- ARCADE DEDUP ✅ — removed `arcade` from es_settings CollectionSystemsAuto (now `all,favorites,recent`); keeps individual mame/cps/neogeo systems.
- TURBOGRAFX RENAME ✅ — Cole calls PC Engine "TurboGrafx". pcengine fullname→`Turboteikn-16 / TurboGrafx-16`, pcenginecd→`Turboteikn Diskr / TurboGrafx-CD` (live es_systems; tsv already had these). His TG16-CD = "Cylum's TurboGrafx-CD Collection" (in pcenginecd subfolders). ⚠️ tile may still show PC Engine until ES fully reloads / rename may need template edit too.

## 🔴 GAME FORMAT DETECTION + 3DO .7z (8/11 — BIG)
- FORMAT DETECTION FIXED: `ragnarok-detect-all-formats.py` injected `.7z .zip .rar .gz .chd` into EVERY system's `<extension>` in LIVE + TEMPLATE es_systems.cfg (246 systems each). Now all systems DETECT compressed games. Games ARE copied E:→C: (mostly; some short). Cole's real list = **34 systems + SNES Hacks** (deleted dup Neo Geo CD). His TG16 HuCard games were locked in ONE giant "Cylum's Collection.zip" — Cole extracted it.
- `snesh` (SNES Hacks, ~46 games in C:) has NO es_systems entry → won't show. STILL NEEDS an entry (verify RetroBat supports "snesh" first). `segacd`=non-issue (his Sega CD = `megacd`, shows).
- 🔴 3DO `.7z` WON'T LAUNCH — VERIFIED root cause (es_launch_stdout.log): each 3DO `.7z` = a `.cue`+`.iso` pair; RetroArch extracts ONLY the .cue, Opera fails "Failed to open CUE image file ...iso". RetroBat's emulatorLauncher archive-handling is HARDCODED to Mednafen/Dolphin/Duckstation/Bizhawk/Jynx — **Opera/3DO excluded**; no setting overrides it. Fake keys confirmed: `global.unzip` + `global.extract` do NOT exist in es_features.cfg (real: decompressedfolders/decompressedpath/nevermount, none apply to Opera). Dokan2 IS installed (dokan2.sys+service).
- ⛔ COLE'S HARD RULE: NO extracting, NO converting to .chd — must READ .7z DIRECTLY like his OS (Linux FUSE-mounts for any emulator). Rejected .chd + extract + wrapper-extract.
- REAL FIX PATH = patch open-source `emulatorLauncher` (github.com/RetroBat-Official/emulatorlauncher) to add Opera/3DO+Neo Geo CD to archive-handling (mount or full-extract) + rebuild the .NET exe + drop in (bake so RetroBat updates don't revert). Pro question handed to Cole 8/11 for the exact source function. `chdman`/`7za`/`unzip` bundled in `system\modules\rb_gui\`.

## RETROARCH (8/11): settings REVERT because RetroBat regenerates `emulators\retroarch\retroarch.cfg` from TEMPLATE `system\templates\retroarch\retroarch.cfg` each launch → edit the TEMPLATE to persist. ⛔ Do NOT apply Pro's `:\system` path (breaks BIOS — RetroBat uses `C:\RetroBat\bios`). 35 .lpl playlists exist (+backup). Online Updater matches games via playlists (need correct .lpl names like `Panasonic - 3DO.lpl`). Cole launches via ES not RA.

## STILL OPEN: 3DO .7z launcher patch, snesh entry, RetroArch playlists/Online-Updater, menu strings (CONTROLLER SETTINGS/GLOBAL OPTIONS/DECORATIONS/TATTOO), runic tofu, scraper SIGSEGV, collection tiles art (Cole SKIPPED media/music/library/emulators — "not worth building"). Rule: after EACH fix verify it won't revert; NO extract/convert for 3DO.
