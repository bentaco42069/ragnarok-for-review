---
name: ragnarok-menu-version-and-back
description: "Every ES menu/submenu bottom = the footer strip IMAGE (art/rag-footer-strip.png), no BACK button. Done in code: MenuComponent::updateGrid + GuiSettings::ragApplyBottom. The menu is drawn by ES code, NOT theme — but its COLORS are theme (getMenuTheme reads menutext/menubg)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-30T10:53:09.459Z
---

# 🗿 MENU: version footer in EVERY menu + BACK button removed (7/30, code + rebuild)

Cole wanted the gamelist footer's look in **every** menu/window (main, options, in-game, sub-windows) and the **giant BACK button gone**. Both are in the ES **binary**, not the theme.

## What the menu reads from the THEME (no rebuild) vs CODE (rebuild)
- **Colors ARE theme:** `ComponentList::render` → `ThemeData::getMenuTheme()` reads `<view name="menu">` → `<menuText name="menutext">` (selectorColor/selectedColor/color) + `<menuBackground name="menubg">`. Proved with a red-box/green-text test. The actual values are VARIABLES in `options/backgrounds/alekfull.xml` (`cselector`=EBF0F6 was the white bar, `cmenubg`, `cselected`); overriding the literals in the menu view works. **Final menu look (in apply-outline.py theme.xml block):** selectorColor `FFCE3AC8` + selectorColorEnd `E0B028C8` = see-through GOLD highlight bar (his pop-up alpha), selectedColor `201704FF` (dark text on the gold bar), menubg `14100C48` (see-through panel). Cole: light-gold text alone was invisible in the menu → he needs the gold BAR.
- **Version + BACK are CODE:** `GuiSettings::ragApplyBottom` (es-app/src/guis/GuiSettings.cpp) built a 2-row text footer: "Til Baka / BACK" + version (with the WRONG ö). **`MenuComponent::updateGrid()`** (es-core/src/components/MenuComponent.cpp) is the shared bottom-row builder every menu uses.

## The fix (7/30)
- **`MenuComponent::updateGrid()`** — replaced the button-grid build with an **ImageComponent** loading `/usr/share/themes/es-theme-alekfull-nx/art/rag-footer-strip.png`, `setMaxSize(screenW*0.62, screenH*0.05)`, wrapped in a `ComponentGrid(1,1)` `setEntry(img,(0,0),false,false)` so it CENTERS (bare image was left-aligned). Sets it as mButtonGrid. → version image on EVERY menu, no BACK. B still goes back (help bar). `#include "components/ImageComponent.h"` added.
- **`GuiSettings::ragApplyBottom`** — same image swap (was the flat two-font text). Now redundant with updateGrid but harmless.
- **Safe:** GuiMsgBox (OK/NO) does NOT use MenuComponent and calls `makeButtonGrid` directly, so its buttons survive. `makeButtonGrid` kept.

## Build + deploy (the pipeline that works)
- Edit source in `build.ROCKNIX-RK356X.aarch64/build/emulationstation-master/{es-app,es-core}/src`, then `scratchpad/relink.sh` (ninja, toolchain on PATH) → builds `.../emulationstation`.
- Deploy: `scratchpad/push-es.sh` scp's to `/storage/es-newbuild.new` → `deploy-es2.sh` on device stops essway, `umount -l /usr/bin/emulationstation`, swaps to `/storage/es-newbuild`, re-binds, restarts, **auto-reverts to es-newbuild.bak if ES fails to start.** Boot hook `es-binpatch-mount.sh` re-binds on boot → persists.
- **Verify menus WITHOUT bugging him:** inject Start (BTN code **315**) to `/dev/input/event4` (rk3562-joystick) via python struct write, then `grim` (env from `find /run -name 'wayland-*'` = `/run/0-runtime-dir/wayland-1`). Screen 1024x768. Scripts: `open-menu-grab.sh`, `grab.sh`.

⚠️ Source edits live in the BUILD TREE (rebuild keeps them); bake into the package/patches for a clean-from-scratch build ([[ragnarok-es-clean-build-debt]]). Links: [[ragnarok-version-footer]] [[ragnarok-carousel-description-outline]].
