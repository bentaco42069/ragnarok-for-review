---
name: bentaco-retroarch-build-punchlist
description: "THE complete RetroArch (PC RetroROK) build punch-list — every problem/item pulled from ALL records + archives 2026-08-23 (Cole: 'find every God damn thing, don't act like one or two things'). + the 12 Pro research questions handed to him. Read before any RetroArch build work."
metadata:
  node_type: project
  type: project
  originSessionId: 4cb09c8a-2014-49cc-aac9-75544f7698b4
  modified: 2026-08-25T12:35:07.252Z
---

# 🎮 RetroArch (PC RetroROK) — COMPLETE build punch-list (compiled 2026-08-23 from every memory + transcript archive)

Cole's plan: **don't recompile piecemeal — get RetroArch build-ready, then build ALL of RetroROK (ES game-count fix + custom RetroArch + Thor + Odin) in ONE shot.** This is the full RetroArch scope so nothing's missed. ⛔ ~15 OPEN items, NOT one or two.

## ✅🎯 2026-08-23 — ES "ALL GAMES" COUNT: FIXED, and it was NOT a recompile (scratch it off the build)
The tile stuck at 21,773 vs ~29,465 = the **`arcade` system was COMMENTED OUT** in es_systems.cfg (`<!--<system>…</system>-->`), so ES never loaded `E:\roms\arcade` (7,747 games). PROVEN by the ES log (parsed every system except arcade) + math (35 gamelists = 29,535 − arcade 7,748 = 21,787 ≈ tile). Traced the source: the "all" collection already recurses and nothing drops nested games — **no recompile.** FIX applied+verified: uncommented arcade in LIVE + TEMPLATE es_systems.cfg + fixed mojibake name. Predicted 29,520; awaiting Cole's-eyes tile confirm. Full detail → DAILY-LOG 8/23 + [[bentaco-pc-es-custom-build-deployed]].

## 🔨 THE CUSTOM COMPILE (one RetroArch build)
1. **Black OUTLINE** around gold XMB menu text — patch WRITTEN `C:\es-build\patches\retroarch-ragnarok-text-outline.patch` (`gfx/gfx_display.c` 8-way outline). OPEN (needs compile). [[bentaco-retroarch-viking-theme]]
2. **Selection HIGHLIGHTER** bar (XMB marker too faint over wallpaper) — patch `menu/drivers/xmb.c` (`xmb_draw_items`). OPEN.
3. **MOUSE cursor + hover-select** on XMB (stock weak on Win11) — patch `menu/menu_input.c`. OPEN.
4. **XMB-vs-Ozone** tradeoff (only XMB shows wallpaper; Ozone good mouse, no wallpaper) — resolve in compile. OPEN.
5. **No compiler on PC** — install **MSYS2/MinGW64** toolchain (`pacman -S mingw-w64-x86_64-gcc make pkg-config git`) → `./configure --enable-vulkan --enable-d3d11 --enable-d3d12` → `mingw32-make`. OPEN.

**🔎 READINESS RECON — verified on disk 2026-08-23 (read-only), for the one-shot build:**
- ✅ IN: the **outline patch EXISTS** → `E:\es-build\patches\retroarch-ragnarok-text-outline.patch` (item 1).
- ❌ OUT: **RetroArch SOURCE is NOT on disk** anywhere (only configs/cheats/system-files under the various `retroarch` folders — NOT the code repo; no `gfx_display.c`/`xmb.c`/`menu_input.c`). → needs `git clone https://github.com/libretro/RetroArch` (or the RetroBat-matched fork).
- ❌ OUT: **MSYS2/MinGW64 NOT installed** (`gcc` not on PATH, no `C:\msys64`). → install toolchain.
- ❌ OUT: highlighter patch (`xmb.c`) + XMB-mouse patch (`menu_input.c`) NOT written yet (only outline done).
- Live RA to replace: `C:\RetroBat\emulators\retroarch\retroarch.exe` (18.6MB, Aug 9). **So the custom RA is NOT buildable until source+toolchain fetched — awaiting Cole's GO to do the setup (his "build on my word" gate).**

## 🔁 SETTINGS PERSISTENCE (RetroBat regenerates live retroarch.cfg from TEMPLATE `C:\RetroBat\system\templates\retroarch\retroarch.cfg` EVERY launch → anything not in the template is wiped — THE revert root cause)
6. **Broad settings-persist**: bake ALL settings into the TEMPLATE. OPEN (partly done). [[bentaco-pc-gamemode-vrr-allm-build]]
7. **Controller input driver REVERTS** to the non-SDL2 one (the only driver the pad works on) — lock `input_joypad_driver` in the TEMPLATE (confirm the working value live — dinput/xinput/sdl2 — don't guess). OPEN. [[bentaco-retroarch-controller-driver-reverts]]
8. Scanned playlists + "show config files" + core mappings got reset — the persist layer. OPEN.

## 🎮 GAMES / SCANNING
9. **Find-all-games recursively** in RetroArch (roms\<system>\**), auto-playlists, WITHOUT scanning box-art PNGs as games. OPEN (RA's version of the ES ALL-GAMES problem).
10. Playlists rebuilt to **30,012 real-CRC** — DONE; but games launch via ES/emulatorLauncher, NOT RA playlists (RA playlists = browse/Online-Updater only; NEVER tell him to launch from RA playlist). [[bentaco-pc-retroarch-playlists-fixed]]
11. Some **cores FAIL** per-game → core-failover (ties to Thor). OPEN.

## ⚡ GAME MODE / VRR / ALLM (bake into installer, auto-on at launch, REAL buttons)
12. VRR button baked to template — DONE. Windows Game Mode reg (`HKCU\Software\Microsoft\GameBar` AutoGameModeEnabled=1) + Windows VRR reg (`DirectXUserGlobalSettings` VRROptimizeEnable=1) + AMD FreeSync (Adrenalin, driver-side) = OPEN, ship in Inno `[Code]`. [[bentaco-pc-gamemode-vrr-allm-build]]

## 💿 DISC LAUNCH
13. Universal `.7z/.zip` disc wrapper (`RagnarokLaunch.exe`, 54 systems routed, cue-repair) — DONE; confirm real-play PS1/PS2/DC. [[bentaco-pc-compressed-disc-universal-launch]]
14. **Direct** `.7z` launch 3DO/NeoGeoCD (no extract, no `.chd`) — patch emulatorLauncher `Controllers\RetroarchController.cs` `ExtractArchive()`. OPEN.

## 🕹️ CONTROLS / HOTKEYS
15. **Three-layer hotkeys** (Function+ / Select+ / Start+) — **ViGEmClient + Nefarius HidHide** daemon (C#/.NET), no double-fire. OPEN.
16. **Universal mapping** across RetroArch + every standalone emulator. OPEN.
17. **Controller dies when the mouse sleeps** — per-device power (mouse + USB hubs + BT adapter, PnPCapabilities/SelectiveSuspend). OPEN.
18. Hotkeys + menu-show baked to template (69 keys) — DONE.

## 🎨 THEME/PARITY · 🌐 MISC
19. Viking theme (wallpaper+NorseBold+gold FFE066) — DONE on PC (template); **OS-side RetroArch** needs same baked in source (PC↔OS parity). OPEN.
20. **Online Updater** on Windows — verify core downloader/buildbot URL works (handheld had the `menu_show_core_updater`/aarch64 bug [[retroarch-online-updater-fix]]). OPEN.
21. **AI-Service → Odin** hijack (RA's AI-Service `ai_service_url` → Odin). OPEN (with Odin). [[ragnarok-autotranslate-REAL-SPEC]]
22. **Netplay for everyone**. OPEN. [[ragnarok-netplay-for-everyone]]

## 📋 THE 12 PRO QUESTIONS (handed to Cole 8/23, ONE block — full text in transcript)
Q1 compile(outline/highlighter/mouse) · Q2 settings-persist + input_joypad_driver lock · Q3 find-all recursive · Q4 core-failover · Q5 GameMode/VRR/ALLM regs+FreeSync · Q6 direct .7z launch (RetroarchController.cs) · Q7 ViGEm+HidHide 3-layer daemon · Q8 universal mapping across standalones · Q9 controller-dies-on-mouse-sleep power · Q10 Online Updater Windows · Q11 netplay · Q12 XMB-wallpaper-vs-Ozone-mouse.

## 🔁📒 2026-08-25 — OS→PC PORT LEDGER (Cole's method proven: "most of this was already done on the handheld — PORT it, don't rebuild"). Read-only verify, touched nothing.
Checked all **43** `E:\es-build\patches\*.py` OS-ES patchers' target source files against the **COMPLETE PC ES fork `E:\es-build\es-stable`** (has es-app+es-core; ⚠️ `C:\es-build\es-stable` is incomplete/stale — docs only, use E:). Result:
- **✅ ~30 patchers target files that EXIST in the PC fork → portable (adapt anchors + apply + recompile, NOT rebuild):** apply-glossy-text, fix-help-4x3, battery-icon-truecolor, battery-in-sliders, battery-only-no-wifi, bilingual-desc, controller-noreinit, folder-art, font-fallback, footer-final, game-menu-footer, **gold-outline-patcher** (capability `setGlow*` confirmed present [[bentaco-retroarch-viking-theme]]), helpbar-fit, infopopup-center, inline-header, keyboard-selector, main-menu-fix, menu-moves, popup-translucent, rage-tier-consent, remove-mainmenu-rage, scrape-notify, scraper-keyless, scraper-mainmenu, scraper-skyscraper, show-ai-translation, ssh-live-icon, subwindow-footer, version-canon, version-size, viewoptions-art, window-glue. (Anchor exactness still per-item — e.g. gold-outline: GuiSettings footer anchor differs, ComponentList anchor matches.)
- **⚠️ handheld-only / differ (NOT a clean port):** `wifi-signal-tiers` (0/4 — NetworkIconComponent/NetworkStateWatcher = OS wifi hardware, N/A on PC); `carousel-max-opacity` (PC fork has a DIFFERENT carousel component, no CarouselComponent.cpp/.h — needs different anchor); `ragnarok-fix-everything` (8/9 present, TextListComponent.h differs).
- **🔎 8 patch non-C++ targets (theme XML / scripts / package.mk) — individual check pending:** apply-norse-names, bilingual-system-desc, **ragnarok-detect-all-formats** (find-all-games — Cole priority), helpbar-pairs, ogonek-fix, performance-sliders, **ragnarok-route-disc-launcher** (disc launch), slash-divider.
- ⛔ "target file exists" ≠ "applies clean" — each still needs anchor-match + recompile + verify before claiming ported. But the headline holds: **the PC ES build is mostly PORTING these, not inventing.** The genuinely PC/RetroArch-only new work stays: RetroArch compile (outline/highlighter/mouse), Skyscraper v3.6.12→v3.20.x, Windows GameMode/VRR/ALLM + Online Updater, the 3-layer hotkey daemon.

Related: [[bentaco-retrorok-master-build-plan]] [[bentaco-do-not-implement-google-fixes]] [[bentaco-pc-scraper-fix-and-count-0813]] [[bentaco-retroarch-viking-theme]]
