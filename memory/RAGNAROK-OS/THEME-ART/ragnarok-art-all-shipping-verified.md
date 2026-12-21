---
name: ragnarok-art-all-shipping-verified
description: "PROVEN 2026-07-22: ALL his menu art, carousel art and status-bar positions ARE in the image. Nothing was missing. The Chinese language stub broke the rendering."
metadata: 
  node_type: memory
  type: project
  originSessionId: 5f0957d3-31d1-43e7-8a8b-d9bb8423d4d4
  modified: 2026-07-22T04:41:45.631Z
---

# 🔴 STOP CALLING HIS WORK MISSING. IT IS ALL IN THE IMAGE.
**2026-07-22. I told him his menu art was missing, then his carousel art was missing. Both times I was WRONG and he corrected me:** *"It's not missing, we have all of the carousel art done, please find it."* / *"I swear to God we built every last single bit of the menu, the options, the tools, the carousel, all of it."* He was right both times.

## Verified by mounting the DELIVERED .img.gz (not a staging dir)

**PER-MENU BACKGROUNDS — `/usr/share/ragnarok/menu-bg/` — 16 files, 12 MB, ALL PRESENT**
`kodi · sound · system · network · scraper · controllers · input · games · collections · advanced · emulator · information · quit · ui · updates · menu-background`
Installed by `packages/ui/emulationstation/package.mk` lines 54-55. The ES patch picks one per highlighted row via `GuiMenu::updateMenuBg()` → `/usr/share/ragnarok/menu-bg/<rowslug>.png`, falling back to `menu-background.png`.

**CAROUSEL ART — installed as `.jpg` into BOTH NX style dirs, NOT as `ragnarok-art/`**
`theme/assets/backgrounds/Artflix/` (424 files) and `.../Alekfull/` (466 files) both contain his `auto-allgames · auto-favorites · auto-lastplayed · music · tools · ebook`, with **9 `*.jpg.stock` backups proving his art replaced the stock images.**
⚠️ `ragnarok-art/` in the theme package is the SOURCE copy, deliberately not shipped. **Its absence from the image is NOT a bug — do not "fix" it.**

**STATUS BAR POSITIONS — correct in the shipped theme**
`clckpos 0.885 0.043`, `battpos 0.06 0.006` — exactly the locked spec.

# 🩸 THE ONLY REAL FAULT WAS THE CHINESE LANGUAGE
With ES running Chinese, the theme loaded `lang/zh_min.xml` (3,385 bytes) instead of `en.xml` (54,335). That stub has no system names, no `font4g`, **no art definitions** — so NONE of the art above was ever looked up. Black carousel, raw `recent/music/tools`, and the main menu showing the carousel through it. **One cause. Everything else was already right.** → [[ragnarok-chinese-ui-root-cause]]

# ⚠️ WHAT I ALMOST BROKE
I "fixed" the see-through menu by forcing `mMenuBg.setOpacity(90)`→255 and the centre alpha `0x00`→`0xFF`. **REVERTED** — his approved design (`Pictures\Ragnarok-Version-Final.png`) shows the menu with its OWN artwork behind the text and it reads correctly. He never had a transparency problem; the art just was not loading. Forcing it opaque would have destroyed an approved look. Backup of my edit: `/home/builder/rehearsal/menu-bg.before-solid`.

# 📸 HIS SAVED DESIGN RECORD — look here FIRST, always
He saved all of it the moment it was approved: *"When we did this stuff I had you save it the moment we were done."*
- **`C:\Users\Benta\Pictures\Ragnarok-Version-Final.png`** ← **THE main menu reference.** Footer reads `Ragnarok/RAGNAROK (V.072915061518) (ragnarok/RAGNAROK)` — he confirmed 7/22 "that is right, all of that looks great". (`Ragnarok-Version-A-Menu.png` is the SUPERSEDED older one — do not use it.)
- **`F:\Files\Ragnarok-Menus-Real.png`** ← **the full set, rows read out of the compiled source**: Main Menu, Sound Settings, System Settings, Performance Manager (Valhalla mode / Ride of the Valkyries), Hold-B Game Menu, Screensaver. **Every menu has its own artwork.**
- Also on F:\Files: `Ragnarok-Tall-In-Menus.png`, `Ragnarok-NorseBold-Menu.png`, `Ragnarok-MainMenu-Preview.png`, `Ragnarok-MenuArt-Carry.png`, `Ragnarok-STATUSBAR-DESIGN-LOCKED.txt`
- And 209 of his screenshots at `F:\Files\Ragnarok-HIS-SCREENSHOTS` ([[bentaco-his-screenshots]]).

# 🔴 THE METHOD ERROR TO STOP REPEATING
Both false alarms came from checking `build.ROCKNIX-RK356X.aarch64/image/system/...` — a **staging directory I had just wiped for a rebuild.** An empty staging dir is not a missing file. **Always mount the delivered `.img.gz`** ([[ragnarok-audit-method]], [[NEVER-GUESS-verify-or-dont]]). Half my "failures" have always been my own bad paths, and this is the same class.
