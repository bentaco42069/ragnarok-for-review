---
name: ragnarok-0805-backlog-and-reverts
description: "8/5 LIVE BACKLOG — the big list of reverted-but-was-working items Cole wants restored + Google-question'd for permanence, plus new placement/UI asks. Master doc on F:. The main-menu Skyscraper scraper code is RECOVERED. Read before touching any of this."
metadata: 
  node_type: memory
  type: project
  originSessionId: e5327669-86fd-48b9-a5c7-52ea16446795
  modified: 2026-08-05T19:28:21.820Z
---

# 🔁 8/5 BACKLOG — reverting items + new asks (all Cole-named this session)

**Cole's method (believe him, he PROVED it): each of these WAS built + working + verified on-device, transcribed in the 8/3–8/4 session archives, then REVERTED. Find the EXACT prior work in the archives, restore it, then Google WHY it reverts so ONE clean build makes it permanent.** Master doc (list + Google questions): `F:\Files\Ragnarok-GOOGLE-reverting-items-master.md` (v2 has a 5-mechanism framework). Round 2 (the 3 Pro got wrong): `F:\Files\Ragnarok-GOOGLE-reverting-ROUND2.md`. ⛔ **NOTHING gets built until the Google Q&A is solid + Cole's go** (his explicit order). [[stop-guessing]] [[newest-info-wins]] [[bentaco-do-not-implement-google-fixes]]

## ✅ ROUND-1 VERIFIED against the source (Google-Pro mechanisms RIGHT, its specific paths/code INVENTED). Durable locations FOUND:
- **Menu moves** (Moonlight/Kodi settings → Services): the real Services group = `s->addGroup(_("NETWORK SERVICES"))` in `GuiMenu::openNetworkSettings` (~line 6019, right before ENABLE SSH). ⚠️ my earlier Moonlight move wrongly anchored on the network-indicator row = the `INFORMATION` group (line 5769) → that's why it landed wrong. Fix = patcher anchoring on `NETWORK SERVICES`.
- **Menu text + ALL golds + outlines:** theme `theme.xml` uses `<menuText name="menutext|menutitle|menufooter">` + `<text name=...>`; current text gold = **`FFCE3A`** (needs → icon gold **`FFE066`**); `glowColor`/`glowSize` already used (22×) = the outline mechanism. Bake into `packages/ui/themes/es-theme-alekfull-nx/theme/theme.xml`. (Pro's `<text name="menu_text">`/`views/menu.xml` = invented.)
- **Folder pictures + order:** the modules `gamelist.xml` = `packages/misc/modules/sources/gamelist.xml`, `<folder>` `<image>` + `<sortname>` for order. (Pro's `packages/config/emulationstation/gamelists/` does NOT exist.) Exact Odin/shield/ShieldMaiden mapping = from the 8/3–8/4 archive.
- **🔑 Battery buttons:** the fix `ragnarok-battery-in-sliders.py` EXISTS in sources/ but is **NOT WIRED** in package.mk → THAT's why they revert into the Rage folder. Fix = wire it (~line 468 area, with the other rage patchers).
- **Tiles (icon-up):** the fixed `tools.jpg`/`auto-lastplayed.jpg` ARE committed in `theme/assets/logos/color_logo/` + ship in the image — so a DEVICE-side runtime repaint reverts them (suspect `regen_console_popups.py` in the theme pkg). → ROUND 2.
- **Old Norse tofu:** `Valhagreat.otf` + `NorseBold.otf` ARE baked (theme/fonts/); the tofu = ES `es-core/src/resources/Font.cpp` `getFallbackFontPaths()` (line 274) lacks the runic font → patch that list. → ROUND 2.
- **Valkyrie consent:** `ragnarok-rage-tier-consent.py` IS wired (pkg.mk 468) → `GuiMenu::applyRageTier` → "I UNDERSTAND THE RISKS" popup → `ragnarok-valkyries-engage`. Conflicts with `.patch` `0102-ragnarok-rage-window.patch` (who-wins?) + the popup renders full-screen black (perf-bg?). launchGame REAL sig = `bool launchGame(Window*, LaunchGameOptions)` (Pro's `void launchGame(Window*)` + `ViewController::launch` = wrong). → ROUND 2.
- Other rage patchers present: `ragnarok-remove-mainmenu-rage.py` (467), `ragnarok-rage-tier-consent.py` (468), `ragnarok-battery-in-sliders.py` (unwired). Duplicate-sliders + tier-order causes still to pin.

## ✅ ROUND-2 VERIFIED (Pro mostly WRONG again — incl. one DANGEROUS answer). COMPLETE plan: `F:\Files\Ragnarok-VERIFIED-permanent-fix-plan.md`
- **⚠️ Pro said DELETE `0102-ragnarok-rage-window.patch` — that's a 5,209-line patch that BUILDS the whole Rage window; `ragnarok-rage-tier-consent.py` anchors ON it. Deleting it = lose the window + consent. DO NOT.**
- **Font (F) SOLVED:** `Font.cpp getFallbackFontPaths()` real anchor = `std::vector<std::string> paths;` (fallbackFonts list = fontawesome/DroidSansFallback/Korean/Arabic/Hebrew, NO runic). Patch it to add the runic font. Real shipped path = **`/usr/share/themes/es-theme-alekfull-nx/fonts/Valhagreat.otf`** (Pro's `/usr/share/emulationstation/themes/...` = WRONG).
- **Consent (B3/B4):** device binary HAS the gate (4 matches applyRageTier/"I UNDERSTAND THE RISKS") = it WORKS. The only issue = the popup is FULL-SCREEN BLACK: `GuiTextEditPopupKeyboard` bg = `theme->Background` = theme `<menuBackground name="menubg">`/popup centerColor = **`000000FF` (opaque black)** → change to translucent (theme already has `14100C48`). Pure theme.xml edit.
- **Tiles (E) = RESOLVED / HOLDING:** source + /storage + live device ALL match known-good FIXED md5 (tools=185cde7e..., auto-lastplayed=dc2662eb...). NO build script repaints them (`regen_console_popups.py` = PNGs only + UNWIRED). If Cole sees them old = ES image cache, not a file revert. Don't claim "fine" — say the FILE is fixed, a reload refreshes the render.
- **NET: every A–I item traced to its durable fix (see the F: plan). Build ALL at once on Cole's go — ⛔ not before.** [[bentaco-do-not-implement-google-fixes]]

## 📋 ROUND-3 SWEEP (8/5) — MORE reverts/problems Cole asked me to comb the whole record for. Doc: `F:\Files\Ragnarok-GOOGLE-reverting-ROUND3-sweep.md`
Theme/build fixes I already know (fold into the batch): **J** text→black = `gamelists11.xml` `<primaryColor>${cgamelisttext}</primaryColor>` variable reverting; **K** highlighter→white = `<selectedColor>9C6B10FF</selectedColor>` (darkness-3 gold) reverting; **O** "Install ROM Directories" entry black-bar/invisible = pairs with the Font.cpp glyph fix (F). All mechanism 2 (theme.xml/gamelists11.xml).
Genuine Pro questions (engine/boot): **R3-A** ~2s BOOT BLACK GAP (fire splash `/dev/tty0` → black → ES splash; ⛔don't touch AlternateSplashScreen; hold the frame until ES draws) [[ragnarok-boot-blackgap-splash-handoff]]; **R3-B** charger-present-AT-BOOT = FREEZE (unplug=clean boot; RK817); **R3-C** two-font DESCRIPTION box (one TextComponent → NorseBold bleeds over Old Norse; menu rows solved via `ragMakePairRow` dual-font, desc container not ported — asked 3×); **R3-D** calendar `date_var.xml` may ship STATIC (no device writer found).
Verify-not-assume: **Q** main-menu-open crash (historic heap-abort, font-glyph suspect) — opened fine this session, likely resolved, confirm on fresh flash. ⚠️ GOLD history (don't re-break): D4AF37→FFCE3A→**FFE066** (current); FFD700 = past mistake (yellow). [[ragnarok-gamelist-highlighter-darkness3]] [[ragnarok-glossy-text-blackout-rootcause]]

## ✅ ROUND-4 (final unknowns) — doc `F:\Files\Ragnarok-GOOGLE-reverting-ROUND4-final.md`. KEY resolution:
- **🔑 THE GOLD/TEXT/HIGHLIGHTER REVERT CAUSE = colors are per-BACKGROUND variables.** `${cgamelisttext}`/`${chelptext}`/`${cselector}` are defined in `theme/options/backgrounds/artflix.xml` + `alekfull.xml` (NOT just theme.xml). Color depends on the selected background → durable fix for D/J/K = set FFE066 gold / 9C6B10 selected / visible text / glow 000000 in **BOTH** background files.
- **Kodi settings move (G):** entry at `GuiMenu.cpp` ~L2210 (`// KODI SETTINGS`) → patcher moves to `NETWORK SERVICES` group (like Moonlight, anchor `addGroup(_("NETWORK SERVICES"))`).
- **Folder art (C):** CLOSED carousel tile = generic `folderImage` (ImageGridComponent.h:961); OPEN = `md_image` from the folder's gamelist `<image>` (DetailedContainer.cpp:462). → R4-A asks how to get a SPECIFIC folder's own art on the CLOSED tile.
- **date_var.xml** ships `<todaydate>%d %b %Y</todaydate>` = a VARIABLE (needs a device writer = R3-D).
- Still-open Pro Qs: R4-A (folder closed-tile own-art), R4-B (does Valhagreat cover ð/æ/ǫ AND runes U+16A0-16FF, or need NotoSansRunic), R4-C (does translucent menubg wash out ALL menus or just the popup).

## ✅✅ R4 VERIFIED — ZERO OPEN QUESTIONS. Whole list has a real-anchor durable fix.
- **R4-B FONT = SOLVED (1 line):** fontTools proved Valhagreat.otf COVERS ð/æ/ǫ (diacritics fine); only the RUNES (U+16xx, ᛗ ᚱ) tofu. **`NotoSansRunic-Regular.ttf` is ALREADY shipped** (`/usr/config/emulationstation/resources/`). Fix = add `":/NotoSansRunic-Regular.ttf"` to the `fallbackFonts` list in `es-core/src/resources/Font.cpp getFallbackFontPaths()` (uses `:/` RESOURCE paths, filtered by `ResourceManager::fileExists`) via a wired patcher. (Pro's "download NotoSans + absolute /usr paths" = unnecessary/wrong; use the `:/` resource that's already there.)
- **R4-C POPUP = SOLVED:** real anchor = `es-core/src/guis/GuiTextEditPopupKeyboard.cpp` L110-111 `mBackground.setEdgeColor(theme->Background.color); mBackground.setCenterColor(theme->Background.centerColor);` (NOT Pro's `mMenuTheme->menuBackground.color`). Hardcode a translucent center color there → only keyboard popups change, menus stay solid.
- **R4-A FOLDER ART = SOLVED, NO C++ PATCH (Pro fully wrong).** Proven chain: `GridGameListView::populateList` L194 → `getImagePath(file)` for EVERY item incl folders → `getImagePath` L122/130 returns `file->getImagePath()`/thumbnail → `FileData::getImagePath` L377 returns `MetaDataId::Image` (the gamelist `<image>`). Grid sets NO `imageSource` → default **THUMBNAIL** (`ImageGridComponent.h:463`) → **the CLOSED folder tile reads the folder's `<thumbnail>`** in gamelist.xml (generic `:/folder.svg` is only the empty-fallback). OPEN view = `<image>` (md_image). **CULPRIT FOUND:** `packages/misc/modules/sources/gamelist.xml` has a `<thumbnail>./images/tools-shieldmaiden.jpg</thumbnail>` = the shield Cole sees. **FIX = pure gamelist edit:** set Odin's Blessings + Rage `<folder>` `<thumbnail>` (closed) + `<image>` (open) to the Odin art. Exact Odin file per folder = from 8/3–8/4 archive. Easiest item on the list. **✅ Pro CONFIRMED (8/5): no C++ patch, set BOTH tags, path must exist relative to the gamelist, bake in source gamelist so it survives.** Odin's Blessings folder = `./MOD_TOOLS`.
- **🏁 The Google loop is DONE. Every A–Q item has a verified durable fix with the REAL source anchors.**

## 🔨 BATCH-1 BUILT + DEPLOYED to .54 (8/5) — 5 code fixes, all WIRED patchers (survive flash). New ES binary md5 **69b4db62...**, backup `/storage/es-newbuild.bak-batch1`.
- **Scraper** = `ragnarok-scraper-mainmenu.py` (+ committed `ragnarok-scraper-mainmenu.cpp`) rewrites `openScraperSettings` to Cole's approved Skyscraper live-progress. Wired pkg.mk after keyless. (readAllText is in `utils/FileSystemUtil.h` already-included; only added `<chrono>`+`<thread>`; the `utils/FileSystem.h` include DOES NOT EXIST — don't add it.)
- **Runic tofu** = `ragnarok-font-fallback.py` adds `":/NotoSansRunic-Regular.ttf"` to `Font.cpp getFallbackFontPaths()` (anchor `":/fontawesome-webfont.ttf",`). NotoSansRunic already ships in `/usr/config/emulationstation/resources/`.
- **Popup black** = `ragnarok-popup-translucent.py` hardcodes `GuiTextEditPopupKeyboard.cpp` L111 `mBackground.setCenterColor(0x000000C8)` (was theme->Background.centerColor opaque). Keyboard popups only; menus stay solid.
- **Moonlight → Services** = fixed `ragnarok-menu-moves.py`: ⚠️ Norse-names renames the addGroup STRING (`NETWORK SERVICES`→`Netþjónustur / Network Services`), so anchor on the STABLE `\t// NETWORK SERVICES\n\ts->addGroup(...)\n` comment+group regex (a scoped `_("NETWORK SERVICES")` anchor MISSES + drops Moonlight entirely!). + Update Gamelists at TOP of Collection.
- ⚠️ BUILD: `./scripts/clean emulationstation && ./scripts/build emulationstation` with **clean PATH** `export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin` (the inherited Windows PATH `/mnt/c/Program Files` breaks the scripts = the `C:/Program` 127 error). Run INLINE, not via a script-file (`bash -c '/path/script.sh'` fails via run_in_background). ⚠️ a bad `sed \#...#` delimiter with `#include` corrupted the build-tree GuiMenu.cpp (8055 garbage lines) — clean build regenerated it. Use PYTHON for edits, not sed-with-#.

## 🎯 THE GOLD TARGET (8/5, SAMPLED off his live icons — do NOT guess this again):
Cole wants ONE gold everywhere = **the WiFi/BT/SSH/battery icon gold**. Sampled from a grim shot: icons **peak at ~`#FEE8A2` ≈ `#FFE9A6`** (bright champagne) with a metallic gradient down to ~`#F9DB84` avg. **FFE066 (what I'd used) is DEEPER/yellower — NOT a match.** So the target for text+everything = **`#FFE9A6` champagne + thick black outline**. 🔑 KEY: champagne text looked washed-out BEFORE ([[ragnarok-0802-gold-gradient-icons]] reverted it to FFE066) **because it had NO outline** — now WITH the `000000FF` glow behind it, champagne should pop. Confirm with Cole before the mass sweep (gold is his art call). Help bar already set to FFE066 as a sample; will move to FFE9A6 on his go.

## 🎨 BATCH-2 (theme/art) — BAKED IN SOURCE 8/5, NOT yet deployed to .54 (theme files are COMMITTED source = durable, no patcher needed):
- ✅ **Gold → FFE066:** `FFCE3A`→`FFE066` (8 hits each) in `theme/options/backgrounds/artflix.xml`+`alekfull.xml`. Now matches gamelist golds (`cgamelisttext/clockcolor/cglicons` already FFE066). The 5 menu-text vars (`cmenutext/cmenutitle/cmenufooter/cmenusubtitle/chelptext`) + cgtselect/cgtbgedge* all moved.
- ✅ **Black outline ON for all themed text:** `ctextglow` `00000000`(transparent)→`000000FF`(black) in BOTH bg files, + bumped `glowSize 0→2` on the 4 theme.xml status-bar texts (clock, date_display, dt_divider "/", batteryText) and 1 gamelists11 label — but ONLY where `glowColor=${ctextglow}` (precise regex, left the hardcoded-000000FF ones alone). Verified 0 `${ctextglow}` elements still at size 0, and 0 hardcoded-transparent glows remain. `description`/`md_description`/`systemInfo`("N Games")/system-name pair were ALREADY 000000FF size 2-7 (so the description outline Cole said "reverted" is present in source — it only reverted on his LIVE device; deploy restores it).
- ✅ **Folder art:** Odin's Blessings (`./MOD_TOOLS`) `<image>`+`<thumbnail>` = shield `tools-shieldmaiden.jpg` → `odin-blessings.jpg` (2 swaps). Rage folder stays `odin-blessings.jpg` (Cole wants Odin on both).
- ⏳ **STILL OPEN (need Cole):**
  - **Highlighter (ASK HIM):** `cselector/cselectorend`=EBF0F6 (the WHITE highlighter he says keeps reverting/wrong). newest-info-wins: his 8/5 "white highlighter reverting is a problem" SUPERSEDES memory [[ragnarok-menu-color-EBF0F6]] (which said EBF0F6 intended). Target color UNKNOWN — gamelist uses `9C6B10FF` dark gold. DON'T guess; get his call.
  - **Left status ICONS outline** (WiFi/SSH/battery SVGs) = SVG `stroke`, separate harder task — NOT done.
  - **Menu-ENTRY text bigger + outlined** = ES C++ menu (MenuTheme), not a theme.xml text element — needs investigation, may not glow. NOT done.
- Still deferred: battery→sliders (patcher exists unwired, + remove from RAGE gamelist), dup-sliders, tier-order. Pending Pro: boot gap, charger freeze, two-font desc, calendar.
- ⚠️ theme dir has my old `*.bak-*` files (gamelists11.xml.bak-prehighlight etc.) — [[ragnarok-glob-ships-backups]]: PURGE before any image build.
- DEPLOY method for .54: batch-1 used SSH — re-confirm auth (password `[REMOVED]`, key, or sshpass) before the theme push; hold push until Cole finishes testing batch-1 (theme reload restarts ES).

## 🎯 Scraper — CODE ALREADY RECOVERED (highest-value)
Main-menu Scraper → Skyscraper LIVE-progress rewrite. **The exact approved code still exists on disk:** `C:\Users\Benta\AppData\Local\Temp\claude\C--Users-Benta--claude\fac04a0c-6921-4593-861a-c990a765e7e1\scratchpad\scrape_mainmenu.cpp` (rewrites `GuiMenu::openScraperSettings`: pick system(s) → SCRAPE NOW → runs `/storage/ragnarok-scrape` in a bg `std::thread`, LIVE `AsyncNotificationComponent` popup = title `Skyscraper  N / Total` + game name parsed from `/tmp/rag-bulk.log` `Game '<name>'` + `#cur/tot`, sentinel `/tmp/rag-bulk.status`, "finished" toast; needs `#include <chrono>` + `utils/FileSystem.h`).
- **REVERT CAUSE (confirmed):** that rewrite was a BUILD-TREE edit, **never baked as a patcher** → died on rebuild. Current source = stock `pushGui(new GuiScraperStart(mWindow))`.
- **Survived (still wired, package.mk 463/464):** `ragnarok-scraper-keyless.py` (dev key `bmdhacks`) + `ragnarok-scrape-notify.py` (the popup styling Cole LOVED: gold text, black outline, no box, animated bar, top-centered — "looks amazing up there all golden").
- **FIX:** turn `scrape_mainmenu.cpp` into a wired patcher (anchor stock `openScraperSettings` → replace body), wire before scrape-notify, rebuild ES, deploy. Then it can't revert.

## 🔥 Ragnarök's Rage folder / perf window (all reverted)
- **Battery buttons** (Size + Calibration) belong in the SLIDERS window; keep reverting INTO the Rage folder (both back in Rage now).
- **Duplicate wrong-pictured "sliders" button** in Rage — keeps returning.
- **Tier ORDER wrong** in the Rage folder (5 tiers were correctly ordered before).
- **Valkyrie consent:** Ride of the Valkyries needs TYPED consent that BLOCKS Thor + Surtr until typed; keeps reverting to "that other form."
- **Valkyrie consent POPUP** = full-screen BLACK background now (wrong) → should be a small popup (it does let him type). [[ragnarok-0804-vpro-source-bakes]] (tier-consent = `ragnarok-rage-tier-consent.py`).

## 🖼️ Folder pictures (closed + open) — exact mapping is in the 8/3–8/4 archives
- Odin's Blessings (Tools) shows a SHIELD (wrong) → should be ODIN. "Shield Maiden" is on closed Odin's Blessings folder in Tools (needs fixing).
- Ragnarök's Rage: ODIN on the CLOSED Rage folder + on the Rage OPEN folder. [[ragnarok-menu-picture-rule]]

## 🟡 Golds + outlines (colors revert even untouched)
Bright gold `#FFE066` (the LEFT corner icons; sheen `#FFE9A6`) on EVERYTHING + BLACK OUTLINE: all icons, calendar, clock, slashes, popups, descriptions. Ask Google WHY colors revert (untouched) + WHY outlines keep getting removed. Reuse theme outline = `glowColor 000000` + `glowSize`. Theme src `packages/ui/themes/es-theme-alekfull-nx`.

## 🎯🖼️ Tile icons + 🔤 Old Norse titles (revert)
- Tools/Last-Played tiles keep sliding back DOWN (icon-up won't stay). Cause: gold-fixer repaints from `color_logo_orig` → seed there too. [[ragnarok-tile-icon-fix]]
- Bilingual title **Old Norse side reverts to gibberish/tofu** — won't stay Old Norse (font fallback). [[ragnarok-font4g-valhagreat-rootcause]] [[ragnarok-runic-names-tofu-fix]]

## 🆕 Placement asks (NOT reverts)
- **Moonlight** → move from Network Settings' INFO/general area to the **SERVICES area (with SSH/Samba)**. ⚠️ my first move landed it in the wrong (info) part — FIND the real services section.
- **Kodi settings** folder → currently buried in System Settings; move to the **SERVICES area** too (it's a service). Same target as Moonlight.

## ⏸️ Parked
- **SD un-mount / eject button:** Cole wants it (stock 4.7 has it). ⚠️ I drafted it BILINGUAL + he was frustrated — do NOT assume bilingual; ask him. Never deployed (he rejected the call). Google question pending: safe-eject sequence on THIS hw. Device: eMMC=`mmcblk0` (internal), SD=`mmcblk1` (currently boot+games) → eject MUST refuse the boot card; works once Ragnarök is on eMMC. [[ragnarok-only-used-systems]]
- **Ports tile (Kodi 21.3):** source baked (package.mk injects the `ports` `<system>`; Cole approved "bake + deploy now"). LIVE-DEPLOY not yet done (device crisis interrupted). [[ragnarok-kodi-plan]]

## ✅ Done this session
- **File Manager FIXED + baked:** `commander` segfaulted (SDL2 wayland has no window-framebuffer). Fix = `SDL_FRAMEBUFFER_ACCELERATION=1` + `SDL_RENDER_DRIVER=opengles2` in `commander.sh` (source + device). Runs now.
- **Update Gamelists → top of Game Collection Settings:** baked + deployed.
- **Device crisis:** stuck `gptokeyb` (a tool left it alive) spammed D-pad input → menu blinking/stuck → killed it + restarted essway = fixed. Harden tools to kill their gptokeyb on exit.

## ⚠️ COLE READS MY THINKING (thoughts stream to his phone). Be accurate IN my reasoning.
I said wrong things in-thought (two SD slots, OS meant to stay on SD) → enraged him. FACTS: ONE microSD slot; Ragnarök currently boots from SD; the GOAL = Ragnarök on the eMMC/chipset (the eMMC-install Google work); Ragnarök image lives on F:.
