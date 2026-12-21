---
name: ragnarok-newpc-wsl-setup
description: "New laptop BENTACOSROG build-env: WSL2+Ubuntu-24.04 LIVE, aurknix-build tree extracted (194G) + verified 2026-08-06. Build command, Cole's decisions, and the black-icon-diagnosis CORRECTION. RESUME HERE for the build."
metadata: 
  node_type: memory
  type: project
  originSessionId: fa5e0c84-676c-4181-8487-8cb72c2210c5
  modified: 2026-08-06T06:19:34.989Z
---

New primary PC = **BENTACOSROG** (Cole's ASUS ROG laptop). SUPERX went for repair; all Ragnarok work moved here. External drive Cole calls **F:** = **E:** on this laptop -> [[ragnarok-newpc-drive-map]]. Internet = Firefox ext -> [[bentaco-firefox-browser-pro]].

Continuity restored 2026-08-05/06: 206+ memories + 12 skills + session-start hook (drive-fixed F->E) + settings.json (bypassPermissions) all on this laptop. Hook loads memory every session start.

## ✅ BUILD ENV IS LIVE (2026-08-06 ~01:30 EDT)
- **WSL2 + Ubuntu-24.04 installed** (distro `Ubuntu-24.04`, WSL v2, kernel 6.18). User **`builder`** (uid 1000) created. `zstd` installed. WSL networking OK. (Needed a reboot to activate VirtualMachinePlatform; BIOS virtualization was already on.)
- **aurknix-build tree EXTRACTED + VERIFIED** at `/home/builder/aurknix-build` (194G). Confirmed present: `scripts/build`, `sources/emulationstation/emulationstation-master`, `es-core/src/components/HelpComponent.cpp`, full ROCKNIX tree (packages/ projects/ target/ build.ROCKNIX-RK356X.aarch64/ ...). Source tarball: `E:\PC-backup-20260805-PM\aurknix-build-FULL-0805PM.tar.zst` (87G zst).

### BUILD COMMAND (gotchas from [[ragnarok-0805-backlog-and-reverts]]):
`wsl -d Ubuntu-24.04 -u builder -- bash -lc 'cd /home/builder/aurknix-build && export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin && ./scripts/clean emulationstation && ./scripts/build emulationstation'`
- MUST use the clean PATH (inherited Windows PATH -> `C:/Program` 127 error). Edit source with PYTHON not sed-with-`#`. Only WIRED PATCHERS survive clean; build-tree edits die = "reverts". Purge theme `*.bak-*` before any image build.
- ⚠️ WSL/MSYS path gotcha: pass Linux paths INSIDE `bash -lc '...'` (bare paths as args to wsl.exe get mangled to `C:/Program Files/Git/...`).

## 🔴 BLACK-ICON DIAGNOSIS CORRECTED (2026-08-06 — read the REAL source)
Memory said "patch HelpComponent.cpp so glow hits text not icons." **THAT IS ALREADY HOW THE REAL SOURCE WORKS.** In `HelpComponent.cpp` the glow (`mStyle.glowSize`) is set on the TEXT label `lbl` ONLY (~L127-132); icons are separate `ImageComponent`s colored by `setColorShift(iconColor)` (L104), rendered on their own pass (L224-235). **The glow NEVER touches the icons.** So the black-box icons are NOT a glow problem and there is NOTHING to patch in HelpComponent for it. Real cause = the help-icon **SVGs** (the failed black-outline bake -> nanosvg renders a solid black box) or the **iconColor** value. DO NOT invent a HelpComponent patch. VERIFY ON DEVICE (grim) before touching -> [[ragnarok-device-screenshot-grim]] [[ragnarok-gold-outline-verified-anchors]].

## COLE'S CALLS (already decided — do NOT re-ask, from the record):
- **GOLD everywhere = FFE9A6 champagne** (his icon gold) + black outline. FFE066 baked now was a sample -> [[ragnarok-0802-gold-gradient-icons]].
- **HIGHLIGHTER = selected WORD only, NO bar, `9C6B10`** bronze. Approved 8/1; he HATES bars -> [[ragnarok-gamelist-highlighter-darkness3]]. "reverts to white" = per-background-var bug -> set in BOTH `artflix.xml` + `alekfull.xml`.

## Other state
- Batch-1 (scraper/font/popup/menu-moves) DEPLOYED to .54 (ES md5 69b4db62). Batch-2 (gold+outline+Odin folder art) BAKED IN SOURCE, not yet deployed. File Manager FIXED (commander SDL env vars).
- Device deploy: `[REMOVED]` pw `[REMOVED]`. NEVER build/deploy an image without Cole's word -> [[never-build-without-asking]].
- Other 2 instances (don't touch their work): a50c47d8 = see-through/Viking PC theme; a4711c49 = 30k scrape-art card transfer (Skyscraper, its own WSL).
- Pro mode for Cole (Firefox AI Mode default): about:config `browser.urlbar.update2.engineAliasRefresh`=true + restart; add search engine URL `https://www.google.com/search?q=%s&udm=50` (udm=50 = AI Mode); set as default -> [[bentaco-firefox-browser-pro]].

## RESUME: build env is ready. Next = clean-build ES for a baseline binary, get it on .54, grim the black icons to find the REAL cause (don't guess). Or investigate help SVGs + helpstyle iconColor/glowColor.
