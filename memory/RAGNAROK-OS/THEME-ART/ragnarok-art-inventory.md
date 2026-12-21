---
name: ragnarok-art-inventory
description: "Bentaco's complete custom art set for Ragnarok BT OS — files, slugs, and where each goes. He made ALL of it himself."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

Bentaco made a COMPLETE custom art set for his OS himself (Canva + public-domain classics). All files staged in **`F:\Files\Ragnarok-Art\`**. Source originals live in `C:\Users\Benta\OneDrive\Pictures\` (OneDrive-synced — a folder LISTING can't see them; access/copy by exact name works). **Always check what he actually saved before claiming anything is missing** — [[apply-fixes-be-proactive]], [[show-assets-before-using]]. He got (rightly) furious when told he had pics "left to do" that he'd already made.

## Main-menu option pictures (13/13 — ALL provided)
Each is the see-through background that fills behind the ES Start menu when that row is highlighted. His Pictures filenames → normalized slug (in F:\Files\Ragnarok-Art):
- Games.jpg→games · Controller.jpg→controllers · UI.jpg→ui · collection.jpg→collections · sound.jpg→sound · network.webp→network · input.jpg→input · emulator.jpg→emulator · SCrapper.jpg→scraper · updates.jpg→updates · "system settigns.jpg"→system · Information.jpg→information · quit.jpg→quit
- Menu options come from `GuiMenu.cpp` constructor (build.ROCKNIX-RK356X.aarch64/build/emulationstation-master/es-app/src/guis/GuiMenu.cpp); each addEntry already passes an iconName slot (iconGames/iconSound/iconNetwork/...), so the menu is already built for per-row imagery.

## System / carousel art
- music.webp = Music (Skalds) — the skald w/ frame drum
- ebooks.webp = eBooks — reading scene
- BTOS.jpg (→btos-final.jpg) = Tools (Odin's Blessings) crossed axes, now engraved "BT"+"OS" on the handles. Replaces theme `ragnarok-art/tools.png` + `/usr/share/ragnarok/emblems/ragnarok-emblem.jpg`.
- "Viking Longhouse for os.jpg" = All Games (Mead Hall) = jomsborg-emblem.png (already in tree)
- "OS Fenrir Shield.png" = Favorites (Einherjar) = valhalla-emblem.png (already in tree)

## Boot logo + menu background
- "Ragnarok os log screen.png" = his fire-Viking splash = ragnarok-boot.png (already in tree, 1,105,758 bytes). Wanted at power-on AND as the see-through main-menu background.

## Wiring TODO (the final build)
1. Theme art: drop music/ebooks/updated-axes into `es-theme-art-book-next/ragnarok-art/` + package.mk cp (existing mechanism copies to `_inc/systems/artwork-default/<system>.png`). Convert webp→png/jpg to be safe.
2. Per-menu-option background: code GuiMenu.cpp to load `<slug>` image and render it see-through behind the list, swapping on highlighted-row change. Ship the 13 slug images to a known path.
3. Main-menu background default = his splash (see-through) when no row-specific image.
4. Boot logo: rocknix-splash is a VECTOR fbsplash (main.c has AURKNIX as svg_paths[] letters) — must rework to blit his RASTER png, or replace the splash program. Not a drop-in.
5. Then rebuild ES + theme + splash + image (as `su - builder`). See [[ragnarok-os-fixes-applied]] for the OS fixes already in the tree + build cmd.
