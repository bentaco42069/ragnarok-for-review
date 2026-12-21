---
name: ragnarok-es-pinned-patchers-land
description: "8/6 ROOT-CAUSE of intermittent ES reverts FOUND + FIXED: emulationstation was PKG_VERSION=\"master\" (floating branch) → upstream drift could silently break patcher anchors between builds. PINNED to commit 524b6991. VERIFIED all 35 wired .py patchers + 3 .patch files land clean on it. Also: the correct way to test patcher-landing (apply patches/RK356X/*.patch FIRST, then the .py patchers)."
metadata:
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T23:06:27.832Z
---

# 🎯 8/6 — the mechanism behind "it keeps reverting" was ES floating on `master`. FIXED by pinning.

## ROOT CAUSE (real, verified)
`packages/ui/emulationstation/package.mk` had **`PKG_VERSION="master"`** (repo `github.com/AveyondFly/emulationstation-next`). ES tracked a MOVING branch, so any build could fetch different upstream ES code. When upstream refactors the spot a patcher anchors on (e.g. it moved the version display into `addVersionInfo()`), that patcher stops landing and the feature silently falls back to stock = **the intermittent reverting Cole kept hitting**. Non-deterministic by design.

## THE FIX (done, kept)
Pinned ES: **`PKG_VERSION="524b6991966aee2f5bc8d724f442c06fb57babf9"`** (backup `package.mk.bak-pre-espin`). This is the commit the current tree + all patchers are known-good against ("tools: load based on lang", 2026-07-09). ES can no longer drift → the whole class of drift-revert is dead. To adopt newer ES later, bump the pin AND re-run the landing test below.

## ✅ VERIFIED: all patchers land on the pinned ES (35/35)
Ran the REAL build order against pinned ES: apply `patches/RK356X/*.patch` first, then the 35 wired `.py` patchers in `package.mk` order → **35 land, 0 fail.** So version footer (version-canon), battery-in-sliders, remove-mainmenu-rage, menu-moves, gold-outline, folder-art, ALL of them apply. They are baked AND now can't drift = revert-proof. [[ragnarok-es-clean-build-debt]]

## ⚠️ CORRECT WAY TO TEST PATCHER-LANDING (I got this wrong first — don't repeat)
The `.py` patchers depend on anchors created by the **`.patch` files** applied earlier by the build:
- `0100-ragnarok-menu-bg.patch` — edits GuiMenu.cpp incl. the version block (`setButtonGrid(grid)` = version-canon's anchor) + menu backgrounds.
- `0101-ragnarok-carousel-name-split.patch`
- `0102-ragnarok-rage-window.patch` — builds the RAGE/sliders window incl. the live battery readout `ragBatBuf` (battery-in-sliders anchors on it) + `ragCurrentMenuArt` (window-glue) + the help accessory label (helpbar-fit).
**So: reset ES pristine → `patch -p1 < patches/RK356X/*.patch` (numeric order) → THEN run the .py patchers.** Testing .py patchers on PRISTINE ES (no .patch) throws FALSE "anchor not found" failures. I did that once and raised 4 false alarms (version-canon/battery-in-sliders/window-glue/helpbar-fit) — every one landed once the patches were applied. Restored version-canon to original (my pristine-baseline "fix" was wrong).

## Where the revert-sensitive UI actually lives (baked, all land)
- Version footer (words/fonts/outline/size/color): `ragnarok-version-canon` + `-footer-final` + `-version-size` + `-gold-outline-patcher` + `apply-glossy-text` + `-game-menu-footer` + `-subwindow-footer` → route through `GuiSettings::ragApplyBottom` (Ragnarǫk=Valhagreat, RAGNAROK+digits=NorseBold, gold #FFCE3A, black glow, bottom).
- Rage/"Ragnarök" wordmark removed from main menu: `ragnarok-remove-mainmenu-rage`.
- Battery Size + Calibration inside the sliders window (under the `ragBatBuf` readout): `ragnarok-battery-in-sliders` (needs 0102 patch first).
- Moonlight→Network + Update→Collection-top: `ragnarok-menu-moves`.
- Rage/Odin/Tools art: committed assets in `packages/misc/modules/sources/images/`.

⛔ Reminder: only the NEXT build carries all this; Cole's current card is an OLDER image built before some of it was wired. See [[ragnarok-blackbar-folderart-BAKED]] [[bake-and-save]].
