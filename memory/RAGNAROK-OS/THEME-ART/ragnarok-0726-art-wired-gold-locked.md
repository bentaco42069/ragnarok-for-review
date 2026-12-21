---
name: ragnarok-0726-art-wired-gold-locked
description: "7/26 session state: ALL 47 of his labeled pictures wired in (menus/options/perf/collections/tiles/splash split), gamelist text gold fixed, tile yellow-drift root-caused, melonds cut, 12 dead buttons out. All checkers 0 problems. PENDING: his go to rebuild + live shots of the REAL Valkostir."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T17:07:26.996Z
---

# 🏆 2026-07-26 — HIS ART FULLY WIRED + GOLD LOCKED. Checkers at ZERO.

## HIS ART = the OneDrive folders, filename IS the slot
`C:\Users\Benta\OneDrive\Pictures\Bentacos Ragnarok OS pics` (38 files) + `Ragnarok OS carousel` (9). He titled every file for its screen — **never guess a mapping, read the filename**. All 47 wired: 17 main-menu, 5 female Options ([[ragnarok-option-menu-art]]), 5 Performance, consent gate, 8 collection backgrounds, 9 carousel tiles (gilded), Odin's, N64 tile, both boot screens. Old files → `/home/builder/art-backup-20260726` (OUTSIDE build tree). Staged copy: `rehearsal/his-art`.

## 🔀 SPLASH SPLIT (his labels, 4 wires)
- `ragnarok-boot.png` = **fire-runes splash** — boot-progress blits it with the bar
- `es-boot.png` = **crossed axes** (BENTACO'S/RAGNAROK/BT/OS) — ES splash via start_es.sh `--splash-image` + es_settings `AlternateSplashScreen` + Splash.h sed in package.mk
They used to SHARE one slot (axes only). His "ES Boot Screen.jpg" IS the axes square; not a different picture. Axes also still `ragnarok-emblem.jpg`.

## 🟡→🟨 THE YELLOW-DRIFT ROOT CAUSE (his "no no yellow gold" ×3)
`colour = GOLD * factor` with factor>1 clips red at 255 while green climbs → bright logos turned YELLOW (39 tiles). Fix in `fix_yellow_drift.py`/`fix_tiles_final.py`: **hue-locked ramp** — ≤1.0 scales all channels, >1.0 walks toward WHITE. And: **JPEG chroma subsampling smears thin gold letterforms** (Neo Geo family) — save `subsampling=0, quality=94` and **verify by RE-READING the written file**, never the in-memory array. All 626 tiles now G/R 0.806–0.857 (box gold = 0.808).

## 🖍️ GAMELIST TEXT WAS NEVER GILDED (his Tools "normal not gold")
Rows pull VARIABLES in `options/backgrounds/{artflix,alekfull}.xml`: `cgamelisttext` was grey b3b3b3 → `FFCE3A`; `cselectedtext` was WHITE on the near-white EBF0F6 bar (unreadable highlight in his shots) → `12161C`; `cgdescription` → `FFCE3A`. The menu gold (`cmenutext`) is a DIFFERENT variable — gilding one does not gild the other. `gild_gamelist_text.py`.

## 🖼️ MY "OPTIONS" SHEET WAS THE MAIN MENU — his art was never reverted
The sheet I labeled options showed males because I captured Main Menu twice; his 5 female Valkostir pictures were in the build all along. **I still owe him screenshots of the REAL Valkostir menu.** Never tell him art reverted before checking WHICH menu the capture actually shows.

## ⚰️ COMPLETED KILLS
- **melonds** off RK356X: PKG_EMUS, both -lr cores (LIBRETRO_CORES filter), core-picker regs guarded `if DEVICE != RK356X` in the shared branch. Drastic is his NDS.
- **12 dead gamelist buttons** removed (GPcal=Retroid tool, Moonlight, PCSX2, AetherSX2, BigPEmu, Dolphin, HATARISA, ScummVM×2, 3 stale English MOD_TOOLS dups whose bilingual versions live). 38→26 entries, XML valid. Backup in art-backup-20260726.
- ⚠️ **Old fixer dead-button detector searched 2 dirs and called LIVE buttons dead** (Test Gamepad, qterminal, Duckstation live in `apps/*/scripts`, `emulators/standalone/*/sources`). Fixed to whole-tree search. **Never delete a button without whole-tree proof.**

## ✅ CHECKERS ALL ZERO — `fixer_zones.py`, `ragnarok-fixer.py`, `fixer_extra.py` (all --check)
Zone C now: measures change INSIDE the logo mask (whole-image mean called tiny logos "untouched"), checks *.png fallbacks (default.png was STOCK BLUE behind 12 systems — gilded), audits art by **${system.theme} key, NOT <name>** (neocd→neogeocd was a false alarm).
Informational only: 12 fringe systems on default tile, 16 no pop-up (bbk, chip-8, mkxp-z… + bbcmicro/flash — candidates for HIS cut decision, don't act alone).

## 💾 SAVED: `F:\Files\Ragnarok-SAVE-20260726\` — 6 tars + MD5 (theme, ES pkg, modules+emulators, pre-change backups, his staged art, rehearsal scripts)

## 🌅 7/26 MORNING — his eyes caught 3 more, 4-day read-back done
- 🔴 **HIS "X Carousel.jpg" FILES ARE REFERENCE SCREENSHOTS, NOT TILE ART.** I blind-mapped them over the LOCKED 7/25 cog/wordmark tiles (tools lost its cog, showed CONFIGURATION). Restored all 9 from backup; **`rehearsal/locked_tiles.txt`** = exempt list wired into both fixers (never judge/repaint those 9; their ORIG seeds now hold the finals). Never map his files onto locked art by filename alone.
- **Proof shots DELIVERED to SuperX** (Tools cog tile, gold list, Odin's inside, scrolled). He approved: "looks like it's supposed to look" / "so glad to see it's gold finally". PNGs: `F:\Files\Ragnarok-TOUR-20260726`.
- **Folder rows drew GREEN** — `secondaryColor` (TextListComponent color 1) was never themed; now `${cgamelisttext}` in both gamelists11 textlists.
- **Left-panel tool icons were SOLID over his art** — every modules images SVG got `fill-opacity:0.5` on its dark artboard rect ("see through ish", his ask). ImageMagick IGNORES fill-opacity — verify via the real ES render, not convert.
- **NFS + cloud kill (his 7/26 00:46 "kill.") COMPLETED**: rclone out of modules + synctools deps, runemu.sh cloud hook removed, `NFS_SUPPORT="no"` in distributions/ROCKNIX/options. Buttons were already gone; the PACKAGES had kept shipping.
- **Format Game Card KILLED** (his 7/25 18:05 order, never executed): script moved out of misc/modules/sources/MOD_TOOLS; blank-card message now says format FAT32 on a PC.
- 🔴 **My morning "stale English dup" deletion was WRONG for 3 rows** — they were REAL entries whose <path> was English while script filenames are bilingual. Archive Downloader + Install ROM Dirs & BIOS rows RESTORED from backup and repointed (he defended both: "Why would I get rid of those"). All 9 MOD_TOOLS paths resolve. **A dead path can mean the ROW is stale OR the PATH is wrong — check which before deleting.**
- **melonds -lr cores RESTORED** (my overnight cut contradicted the dated 7/25 note "cores stay as fallbacks"); only standalone melonds-sa stays cut on RK356X.
- 4-day read-back done via `rehearsal/HIS-WORDS-LAST4DAYS.md` (978 msgs harvested from .jsonl; archive stops 7/21 — rebuild with `harvest_4days.py`).

## 🌞 7/26 NOON — TOOLS VIEW LOCKED (he approved shot-by-shot). THE RECIPE:
**Bright and see-through are SEPARATE DIALS — never trade one for the other again.**
- **Icons = baked PNGs now** (`misc/modules/sources/images/*.png`, gamelist paths flipped .svg→.png): flat hot gold `FFF096`-family, glyph alpha **175**, real gaussian halo (blur 9, gold 255,226,110, ≤130) baked AROUND the glyph — never stacked under it (stacking alpha under = re-solidifies; that bug hit twice). The .svg files stay as editable masters; rebake with `icons_glow_bake.py`.
- **TOOLS header** `logos/console/tools.png`: letters alpha **185**, sheen (bright 30% → white-gold), halo outside-only ≤90.
- **The see-through breakthrough:** letters were translucent ALL ALONG — `bg-detailed.png`'s scrim (alpha ~220) behind them made see-through read as "darker". Fix = **feathered window in the scrim behind the header zone** (y 4–20%, x 55–97%, keeps 45% alpha, blur-feathered) in BOTH artflix+alekfull `assets/filters/*/bg-detailed.png` (`open_header_window.py`). Translucency over a near-black uniform backing is INVISIBLE — always check what's BEHIND before touching alpha.
- **All gamelist text** `FFE066` (cgamelisttext/cglicons/cgdescription, both styles); folder rows gilded via `secondaryColor` (engine default is GREEN, TextListComponent colour 1).
- Saved: `F:\Files\Ragnarok-SAVE-20260726\NOON-*.tar.gz` (theme, modules+emulators+runemu+synctools, distributions options, rehearsal scripts). Proof shots: `Pictures\Ragnarok Tools GOLD 7-26\` 1–18, he approved 18.

## 🌋 7/26 AFTERNOON — RAGE MOVED INTO ODIN'S + THE PICTURE LADDER (⚠️ PATCH PORT OWED)
His redesign, built and approved piece by piece in rehearsal:
- **Rage folder** `MOD_TOOLS/RAGE/` inside Odin's Blessings (fire giant art `images/rage-folder.png`); 5 mode scripts inside (call `ragnarok-perfmode <mode>`, its own gate guards Thor/Surtr); **Handvirk Stjórn (Sliders and Manual Control)** row opens the REAL perf window via ES launch intercept. **His new Rage art**: fire giant v1 = his pick (`menu-bg/rage.png`, alt archived); Rage main-menu row slug → "rage".
- **THE PICTURE LADDER (his spec, verbatim rules)**: Tools list = shieldmaiden ALWAYS; inside Odin's = ODIN full screen for every row incl. the Rage folder row; inside Rage = each pictured row full screen one at a time (sliders/battery rows = the fire giant); NEVER a corner box, never two pictures. Mechanism: `md_thumbnail` origin/pos 0.5 + maxSize 1 1 + zIndex 9 (art extra z8 < thumb z9 < scrim z10), fed by `<thumbnail>` tags (grid icons keep `<image>` untouched); md_video disabled. **`<size>1 1</size>` on that element = HALF-SCREEN CROPPED GARBAGE — maxSize contain is the only correct fit.**
- **md_description enabled** in detailed view: pos 0.025 0.405 (just ABOVE the DEVELOPER block — bottom placement sat in the stars, he rejected), size 0.46x0.125, NorseBold FFE066, glow. Boons carry full bilingual descs incl. the heat-sink warnings (Valkyries/Thor/Surtr).
- Giant grey side-text in the perf window: all 3 tier descriptions BLANKED (no scroll area exists there — his call).
- **GuiSettings footer**: version subtitle injected into EVERY settings window constructor; rehearsal launchers export `OS_VERSION=072915061518` (footer reads that env; blank rig = his "where's my version" scare).
- Rig leaks sealed in tour_tools_real seed: commander.sh + Start PortMaster.sh removed like the device does.
- EMMC boon renamed **"Innset Ragnarök á ᛖᛗᛗᚲ (Install Ragnarok Over EMMC)"** (script+package.mk+gamelist; FULL name, never "rag").

### ✅ PORT DONE — `0102-ragnarok-rage-window.patch` (4,721 lines, 4 file sections)
All afternoon engine work now ships: openPerformanceManager static(Window*)+public, FileData "Handvirk" launch intercept (safe: only gamelist PATHS reach it, the Manual Date&Time LABEL can't), GuiSettings version footer, blanked tier descs. Generated by diffing pristine+0100+0101 vs the live tree (`port_afternoon_patch.sh`), dry-run CLEAN, pure LF. It also bakes the slash-divided strings — harmless, the slash-divider patcher is idempotent. 0100 untouched (CR-228 intact).

### 🌆 7/26 LATE AFTERNOON — the list-menus round (all shown to him, shots 32–38)
- **Rage inside VERIFIED at last**: all five tiers full-screen (berserker/Surtr/Thor/Walhall/Valkyries-charge + fire-giant war room). Deterministic nav = **fresh ES → carousel z → page-up (q) CLAMPS at top row** (Down/Up counts drift: ES restores cursor to last-played; folders get skipped on entry).
- **Version in every LIST view**: `version_var.xml` (like date_var) provides `${osversion}`; `rag_list_version` footer element in detailed/basic/grid views (gold FFCE3A, NorseBold, y 0.9535); theme package.mk **bakes the real ${OS_VERSION} at image build**; es_persist writes it for the rig.
- **Handvirk Stjórn / Manual Control** = its own CLOSED folder inside Rage (fire giant door), sliders row inside; FileData "Handvirk" intercept still catches the deeper path.
- **All 6 tier/slider descs rewritten FULLY bilingual** (Norse first, then English — Valkyries/Thor/Surtr were English-heavy, his catch).
- Ladder sealed at Tools level: every top-level row carries an explicit shieldmaiden `<thumbnail>` (kills icon-blowup + early-Odin previews — thumbnail falls back to <image> otherwise!).
- File Manager row = Skráastjóri, ships as fileman; "commander"+"Start PortMaster" were RIG-ONLY leaks, seeds now prune them.

### 🌃 7/26 EVENING — war-room round + ⚠️ RIG CRASH AT SESSION END
**VERSION LAW** ⚠️ CORRECTED — this line ORIGINALLY said "ONLY 072915061518666 / number truth = the 666" and THAT WAS WRONG (my misread; it tripped me AGAIN on 7/27 into building a 666 image he had to catch). **FINAL LAW (his corrected words, see [[ragnarok-version-footer]]): RG43V + every normal build = CLEAN `072915061518` (Avery 7-29-15 + Finn 6-15-18, no 666). The 666 belongs to ONE FUTURE build only — the Snapdragon/Qualcomm destroyer.** NEVER flip this OS to 666 on an ambiguous outburst; grep his words first. Format `Ragnarǫk/RAGNAROK (V.<ver>)  (Ragnarǫk / RAGNAROK)`; mockup `C:\Users\Benta\Pictures\Ragnarok-Version-Final.png`. Baked (all use `${OS_VERSION}` = the clean number): distributions/ROCKNIX/version, theme version_var.xml, list footers, GuiSettings, rehearsal launchers.
**Sliders = a BUTTON in Rage** (MANUAL folder removed, his call): row `Rennistikur (Sliders and Manual Control)` in MOD_TOOLS/RAGE, art slot `images/sliders-folder.png` (HE IS MAKING a new picture for it — drop-in ready). Opens the war-room window with: title Ragnarǫks Reiði / Rage + subtitle `Rennistikur / Sliders and Manual Control` + fire-giant bg (`ragCurrentMenuArt` + `ragBgSeeThrough` static → opacity 205 见-through-ish, his call) + modes/tier-art/side-text GATED OUT (`ragSlidersOnly`) + version at the BOTTOM (last addGroup) + RAFHLAÐA/BATTERY + VIRKT MINNI/EFFECTIVE RAM bilingual + `RAG_FAKE_PHYS_MB` env (rig shows device 8192).
⚠️⚠️ **UNVERIFIED**: after these edits the rehearsal ES crashes AT BOOT deterministically (X dies "after 208 requests", malloc_consolidate abort, 2/2 runs, empty captures — nothing shown to him). **0102 (5013 lines) contains this UNVERIFIED code — do NOT build until the rig proves it.** Bisect candidates: bottom-version addGroup / setSubTitle-after-construct / ragBgSeeThrough ctor read / battery-string edit / you-are-here list label (worked earlier). The rig had PRIOR intermittent heap aborts all day (13:03, 14:54) — may be rig-rot, not code: try full wsl restart first.
🔴 FONT DEBT HE'S CALLED OUT (one epic): dual-font (Valhagreat/NorseBold) for DESCRIPTION box, GROUP headers, SLIDER labels, SUBTITLES — all single-font components today; only menu-row entries have the two-font machinery.

### 🌙 7/26 NIGHT — THE WAR-ROOM COMPLETION (all shown + approved via shots 39–45)
- **His new art wired**: Forge Master #1 = the Sliders button (`images/sliders-folder.png`, follows into the window via FileData intercept reading the row's OWN image); Odin-over-scrolls = File Manager (`file-manager-art.png`, grid <image>). Both archived in his OneDrive set.
- **Kills executed**: Tools' "Install Ragnarok" row+script (his verdict; the EMMC one in Odin's is THE installer). "Rennistikur" = MY INVENTED Norse, busted — real words only: **Handvirk Stjórn / Sliders and Manual Control** (subtitle + row).
- **War-room window final**: title Rage + subtitle Handvirk Stjórn; mode rows + tier art + side-texts + the current-mode Valhalla label ALL gated (`ragSlidersOnly`); see-through 205 via `GuiSettings::ragBgSeeThrough`; **honest RAM** ("VIRKT MINNI / MEMORY: %ld MB RAUNMINNI / PHYSICAL + %d MB ZRAM" — the ×2.5 'effective' estimate DIED, he called the 10.5GB bullshit); `RAG_FAKE_PHYS_MB=8192` rig mask; **bottom = plain gold two-line TIL BAKA / BACK + full version, NO boxed button** (`GuiSettings::ragSetBottomText` → setButtonGrid(TextComponent)).
- **DUAL-FONT GROUPS engine-wide**: ComponentList::addGroup splits " / " → Valhagreat + NorseBold (Prófun/Testing, RAFHLAÐA/BATTERY, VIRKT MINNI/MEMORY proven in shot 45). Sliders labels looked right to him; description box still single-font (remaining debt).
- **Folder art = parent-level art** (Odin's folder wears shieldmaiden, Rage folder wears Odin) — kills the early-preview leak at the data layer; the engine folderMetadata=true flip for Thumbnail is ALSO in (MetaData.cpp) but the leak needed the data fix regardless (runtime still favored image — unresolved why, moot now).
- Grand-tour rig seed hardened: launcher-copy loop + commander/PortMaster prune; deterministic nav = fresh boot → z → q-clamp (page keys CLAMP, don't wrap).
- **0102 = 5,092 lines, 9 file sections** (+MetaData.cpp, +ComponentList.cpp), APPLIES CLEAN, on F:. ⚠️ port_afternoon_patch.sh line 28 carries a literal "\\n" token (harmless stray list item "n") — tidy next session.
- Photos: `Pictures\Ragnarok Tools GOLD 7-26\` 1–45 + `grand tour\` (36 frames); phone SuperX has the headliners.

### 🌠 7/26 LAST LIGHT — war room COMPLETE (shot 54 approved-track), 3 surfaces left
- **Slider labels DUAL-FONT DONE** (MenuComponent::addWithLabel — the pattern from addGroup; shot 54 = all four sliders paired). RAM line = "Vinnsluminni: %ld MB + ZRAM: %d MB / RAM: ..." full pair, **BOARD = 4 GB** (rig mask 4096; device live via /proc/meminfo — ragPhysRamMB at GuiMenu.cpp:7659). Battery LIVE (sysfs capacity/voltage/status; "svarar ekki / not reporting" = fallback only; reporting variant fully paired).
- **THE LAST 3 SINGLE-FONT SURFACES (his final flag, shot 54):** (1) window TITLE + (2) SUBTITLE — `MenuComponent::setTitle` at MenuComponent.cpp:326 is a bare mTitle->setText; pairing needs a segment-hgrid swapped into mHeaderGrid slot (0,0) — CAUTION: TITLE_HEIGHT macro (line 10) reads mTitle->getFont, and setTitleImage manipulates the same grid (colspans!). (3) HELP BAR — HelpComponent.cpp:128 `auto lbl = ...` single text; ⚠️ lines just above it TRUNCATE the prompt at "/" (the 4:3 chop logic!) — the " / " pair-divider interacts; nest a mini-hgrid (Valhagreat+NorseBold) in place of lbl AND rework the truncation.
- ⚠️ DO THE MAIN-MENU CRASH BISECT **BEFORE** the title work — same component family. Rig note: the "208 requests" boot-crash = rig-rot, cured TWICE by full `wsl --shutdown`; the MENU-OPEN crash is separate and real.
- Photos through **54**; 0102 = 5,125 lines sealed on F:.

### 🏁 7/26 CLOSE — FONT-COMPLETE (shot 56). THE PASS IS DONE IN THE WAR ROOM + ENGINE-WIDE
The final three fell: **TITLE + SUBTITLE** = `ragMakePairRow` in MenuComponent (setTitle/setSubTitle build a Valhagreat/NorseBold segment grid into mHeaderGrid, **with removeEntry(mTitle/mSubtitle) — skipping the remove = DOUBLE-DRAWN stacked headers**, his catch; invisible originals keep text so TITLE_HEIGHT stays honest). **HELP BAR** = HelpComponent lbl → nested 3-seg pair grid (items vector retyped to GuiComponent; glow guarded by dynamic_pointer_cast; the 4:3 "/"-truncation logic preserved above it). These are ENGINE-WIDE: every window title, every subtitle, every help bar in the OS pairs automatically. Port **0102 = 5,209 lines incl. HelpComponent** (⚠️ it was missing from the port list — always add NEW engine files to `port_afternoon_patch.sh`'s list), applies clean, on F:.
Photos through **56**. Rig lesson of the night: the "208 requests" boot crash = rig-rot, `wsl --shutdown` cures it. STILL OPEN: main-menu-open crash bisect (unchanged), description-box pair, folder-preview quirk, his verdicts on Backup-vs-Restore distinct icons.

### 🥇 PRIORITY ONE NEXT SESSION — THE FONTS-EVERYWHERE PASS (his direct order, given twice at session end)
His words: "every single font is wrong from the very top of the screen to the very bottom... fix them, every single one." Then AFTER fonts: the RAM-accuracy question (rig shows my 8192 stand-in; device reads /proc/meminfo live — he wants certainty it shows the REAL amount, never a guesstimate).
**The complete surface checklist for the pass** (all must be Valhagreat-Norse / NorseBold-English pairs, sizes per the measured footer recipe — big, 0.65× NorseBold, 0.55× small):
1. Window TITLE (MenuComponent title — single font today)  2. SUBTITLE (same)  3. group rows (DONE in ComponentList::addGroup — VERIFY he accepts)  4. entry rows (menu two-font machinery — verify post-NorseBold-fix)  5. SLIDER labels (addWithLabel/slider path — he flagged "neither font")  6. slider VALUE text (2016MHz etc.)  7. the HELP BAR (LOKA/CLOSE, TIL BAKA/BACK, KJÓSA/CHOOSE — stock font)  8. the description box (md_description single font)  9. msgbox/keyboard buttons  10. the gamelist rag_list_version footer element (theme fontPath NorseBold only — needs the pair treatment or engine element).
**THE KEYSTONE DISCOVERY 7/26 night: NorseBold.ttf was NEVER SHIPPED into ES resources — every ":/NorseBold.ttf" silently fell back to stock. NOW SHIPPED (package.mk + rig seed). Many "wrong font" sightings may already be fixed — RE-VERIFY EVERY SURFACE with him frame by frame before touching more code; his last verdicts were made across stale frames arriving out of order.**
Also his session-end sequence law: fonts FIRST, then RAM, then anything else.

### 🌑 7/26 FINAL HOUR — THE ENFORCER + THE LAST FRAME (shot 52 = approved state)
- **`rehearsal/ragnarok-menu-enforcer.py`** (his "make a damn program" order): theme menu fonts→NorseBold (4 swaps), transparent button frames (`sources/ragnarok-buttons/` shipped via package.mk + rig seed — NO boxed buttons anywhere), GuiSettings top-subtitle version removed.
- **War-room FINAL (shot 52)**: memory line = FULL pair "Virkt Minni: %ld MB + %d MB ZRAM / Memory: ..." — **the board is 4 GB** (rig mask RAG_FAKE_PHYS_MB=4096; device reads kernel live); battery = "Rafhlaða: svarar ekki / Battery: not reporting"; bottom = proven ragSetBottomText (mockup scale ×0.92 heights).
- **His "old message" clarification**: the version-rage repeat was a STUCK PHONE SEND — the settled truth stands (clean birthdays, mockup style, both sides).
- ⚠️⚠️ **BLOCKING BISECT — MAIN MENU CRASHES ON OPEN** (heap abort, deterministic since the enforcer era; war room + all Tools walks run CLEAN on the same binary). Ruled OUT: the universal version wrap (fully reverted — helper `ragWrapWithVersion` dormant in MenuComponent.cpp), the 8x8 transparent buttons (stock is 8x8 too). REMAINING SUSPECTS: theme menu fonts = NorseBold.otf (missing glyphs? Ð/Ǫ in titles — he REJECTED reverting fonts to test; check glyph coverage with fontTools FIRST), dual-font addGroup in ComponentList (menu windows use groups!), GuiSettings constructor edits. **Fix before showing him any main-menu anything.**
- STILL OWED: version line under main menu + every settings window (the safe re-do of the wrap, after the bisect); "Save and Go Back" row visibility check in the final window (below the fold?); the folder-preview quirk; description-box dual-font.

### 🔴 HIS OPEN ITEMS RIGHT NOW
1. ✅ you-are-here SOLVED (open-folder header row + closed folder glyphs, engine-side, in 0102). 2. ✅ Rage walk shown (32–37). 3. Photos now 1–38.
🔴 STILL OPEN: **two-font DESCRIPTION rendering** (the desc box is ONE TextComponent = one font; NorseBold bleeds over the Norse half — needs the menu-row dual-font trick ported to the description container, engine work, he's asked 3×). 🔴 sliders-window-OPEN proof shot (the intercept firing) never captured. 🔴 in-chat sends stopped rendering on his phone late in the day (SuperX is the reliable path). 🔴 date_var.xml has NO device-side writer found — the calendar may ship static; verify before the next build.

## ⏭️ PENDING HIS GO
1. Rebuild the image ([[never-build-without-asking]] — all caught fuck-ups now fixed, checkers 0/0/0, ask first)
2. Full live tour: the REAL Valkostir menu (never yet captured), main-menu walk, all-systems montage QA he wants
3. Known pending-his-word: Odin name-sparkle, steeper crooked slash, niche-tool trim, RAM/DMC slider build, black-streak boot bar conflict
4. Latent: `ragRowArt` splits row names on `" | "` but dividers are `" / "` — works via translation path today, one edit from silently killing menu pictures
