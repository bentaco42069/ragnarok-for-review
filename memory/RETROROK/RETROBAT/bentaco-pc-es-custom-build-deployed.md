---
name: bentaco-pc-es-custom-build-deployed
description: PC RetroBat — FIRST custom-built ES exe deployed (two-font bilingual descriptions); how to build/deploy/revert
metadata: 
  node_type: memory
  type: project
  originSessionId: 39dae7f0-f732-4574-ab62-140bec6afedf
  modified: 2026-08-23T16:48:12.904Z
---

**2026-08-09: First custom-compiled EmulationStation exe went LIVE on Cole's PC RetroBat.** Until now every bilingual win (menus, system names, help bar) ran on the **STOCK RetroBat 8.2 exe + config/theme/.po** (all runtime-loaded, no rebuild). Two-font DESCRIPTIONS need a source change, so this is the first real exe swap.

**Build tree:** `C:\es-build\es-stable` (RetroBat stable ES source, git-tracked → revertible). Proven patchers copied to `C:\es-build\patches\` (mirror of handheld WSL `.../emulationstation/sources/ragnarok-*.py`).

**Build cmd:** `"/c/Program Files/CMake/bin/cmake.exe" --build /c/es-build/es-stable/build --config Release -j 16` → outputs `C:\es-build\es-stable\Release\emulationstation.exe` (~6.45MB). Incremental (only changed .cpp recompile). cmake on PATH; VS2022 toolchain drives it.

**Deploy:** copy Release exe → `C:\RetroBat\emulationstation\emulationstation.exe`.
**Revert to stock:** `cp "C:\RetroBat\emulationstation\emulationstation.exe.stock-82-150050" C:\RetroBat\emulationstation\emulationstation.exe` (stock = 8.4MB; also `.orig-retrobat`, `.prebuild-*` backups exist).

**Size note:** my build 6.45MB vs stock 8.4MB — build-config diff, NOT missing features (same source/CMake). Don't panic on the size gap.

**Two-font desc patch (`ragnarok-bilingual-desc.py`):** patches TextComponent.h/.cpp + DetailedContainer.cpp. A description containing `" / "` renders Norse half in Valhagreat, English half in NorseBold, stacked, same color; gated by `setRagBilingual(true)` on `mDescription` only. **PC adaptation vs handheld patcher:** render anchor uses `mOpacity` (RetroBat stable) NOT `getOpacity()` (batocera-master) — fixed in the PC patcher copy. Verified anchors: setText:28, mTextCache:105, onTextChanged:89, mTextLength:128; multiline else at TextComponent.cpp:333-334; render at :215.

**FONT REQUIREMENT (blocker solved):** patcher loads `:/Valhagreat.ttf` + `:/NorseBold.ttf` as resources. `:/` resolves via ResourceManager to `C:\RetroBat\emulationstation\resources\`. Copied the handheld `.ttf`s (from `E:\Files\Ragnarok-THEME-BACKUP-20260722-1441\emulationstation-sources\fonts\`) into BOTH `C:\RetroBat\emulationstation\resources\` AND `C:\es-build\es-stable\resources\`. Theme itself uses `.otf` in the theme folder; resources need the `.ttf`.

**Remaining rebuild waves (verified/ready, applied in order + test each):** helpbar-fit (`ragnarok-helpbar-fit.py`/`fix-help-4x3.py`), popups (`ragnarok-popup-translucent.py`+`ragnarok-infopopup-center.py`), black outlines (`ragnarok-gold-outline-patcher.py`), Skyscraper-as-scraper (`ragnarok-scraper-skyscraper.py` — **Linux-only**, reroutes to `/usr/bin/ragnarok-scrape`; PC needs it rerouted to `Ragnarok Scrape All.bat` via ShellExecuteA, verified param `ShellExecuteA(NULL,"open",<bat>,NULL,NULL,SW_HIDE)`).

## ✅🎯 2026-08-23 RESOLVED — ALL GAMES COUNT WAS **NOT A RECOMPILE**. Root cause = the `arcade` **system was COMMENTED OUT** in es_systems.cfg (`<!--<system>…</system>-->`), so ES never loaded `E:\roms\arcade` = 7,747 games missing (21,773 vs ~29,465). PROVEN: ES log parsed every system except arcade; 35 gamelists total 29,535 − arcade 7,748 = 21,787 ≈ the 21,773 tile. Traced the source: `populateAutoCollection` (CollectionSystemManager.cpp:993) already recurses via `getFilesRecursive(GAME)` and NOTHING filters nested games (displayedOnly=false) — nested was never the issue, no recompile needed. FIX: uncommented the arcade `<system>` in the LIVE `es_systems.cfg` AND the TEMPLATE `C:\RetroBat\system\templates\emulationstation\es_systems.cfg` (anti-revert) + fixed mojibake `LeikhÃ¶ll`→`Leikhöll`. Backups `.bak-arcade-enable-20260823-*`. Predicted tile next launch = 29,520. ⛔ Ignore the "resolve reach-path before recompile" note below — the reach-path was always fine; source `.cpp` ARE on disk at `E:\es-build\es-stable` (not C:). Awaiting Cole's-eyes tile confirm. **DEAD PRIOR THEORY ↓ (kept for history):**

### ⚠️🔴 (superseded) 2026-08-23 — ALL GAMES COUNT RECOMPILE: RESOLVE THE REACH-PATH CONFLICT BEFORE BUILDING
The ALL GAMES tile shows 21,773 (Cole wants ~29,465); ~8,830 nested-subfolder games (`./Classic Game/x.sfc`) are dropped from the flat auto-"all" collection. A recompile of `es-app/src/CollectionSystemManager.cpp` `populateAutoCollection` (→ `getFilesRecursive(GAME)`) is the CANDIDATE fix — but it is NOT proven, and my own record disputes it: on **8/13 the tile showed 29,000+ with the IDENTICAL plain `CollectionSystemsAuto="all"` config and NO recompile** (DAILY-LOG `## 2026-08-22`). The only diff was how ES *reached* games (8/13 = `C:\RetroBat\roms\<code>`→`E:\roms\<Name>` symlinks + fully-scraped gamelists; now = direct-path repoint + hand-fill). So the exe already counts 29k when the reach/gamelist structure is right. Cole BANNED symlinks (so the 8/13 route is dead) — but that means the real fix may be the **gamelist/`<folder>`/path structure (cheap)**, NOT a recompile. ⛔ On Cole's GO: FIRST prove why direct-path+hand-fill drops the nested games from the tile when symlink+scraped-gamelist did not; recompile ONLY if it's genuinely a recursion gap. Also: ES source `.cpp` submodules were NOT on disk as of 8/22 (`C:\es-build\es-stable` = top-level only) → re-fetch (`git submodule update --init --recursive` / re-clone RetroBat ES fork) before any build. [[bentaco-retroarch-build-punchlist]]

Related: [[bentaco-pc-retrobat-working-and-controller]] [[ragnarok-bilingual-complete]] [[bentaco-pc-retrobat-scraper-build]]
