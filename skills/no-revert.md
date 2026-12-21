---
name: no-revert
description: Never overwrite working work. Trigger before changing anything that already works -- prove it is wrong against the newest record first. Remember only the PERSISTENT source survives (OS patchers; PC RetroBat templates / committed ES source) -- a live or build-tree edit reverts and looks like you broke it.
---

# Never revert working work

Cole's single most-repeated rage on this project: I break or undo things that were ALREADY
working. A fix proven live days ago comes back broken; an approved name gets resurrected to a
dead one; a working setting gets "fixed" into a broken one. He said it flat: **"I never want to
deal with you constantly reverting what you are doing."**

## The FOUR ways I revert his work (all documented, all real)
1. **Build-dir-only edits die on a clean rebuild.** Edits in `build.ROCKNIX-*/build/emulationstation-master/…`
   are DESTROYED when the build re-extracts pristine source and re-runs the patchers. Only a
   **patcher** (`packages/ui/emulationstation/sources/*.py` wired in `package.mk`) survives. The
   black-bar + Odin/Rage folder-art fixes were proven live, then a later rebuild wiped them
   because they lived only in the build dir. ([[ragnarok-blackbar-folderart-BAKED]])
2. **ES PROGRAM fixes lose the boot race.** The patched binary is bind-mounted over
   `/usr/bin/emulationstation`; ES often loads the STOCK program first, so compiled-in fixes
   vanish. File/theme fixes persist; program fixes don't — until a real flash. ([[ragnarok-0802-revert-hunt-state]])
3. **I "fix" something that was already right — off stale/partial info.** Reverted his approved
   "Allir Leikar" back to a dead "Mead Hall" off an old grep hit; changed a working RetroArch
   bind assuming the wrong value and broke it. ([[NEVER-GUESS-verify-or-dont]] [[newest-info-wins]])
4. **PC: live configs REGENERATE from templates; uncommitted source gets wiped.** RetroBat rebuilds
   the live `emulators\retroarch\retroarch.cfg` from `system\templates\retroarch\retroarch.cfg` on
   **EVERY launch** (and `config_save_on_exit="true"` overwrites live edits made while RA is open).
   The custom **ES fork** (`C:\es-build\es-stable`): uncommitted edits die on any git checkout/update.
   So a PC config I "fix" in the LIVE file works once, then **reverts** — this IS the RetroArch revert
   Cole hit (8/13). Edit the TEMPLATE / commit the source. ([[bentaco-retroarch-viking-theme]] [[bentaco-pc-statusbar-and-antirevert-0811]])

## The rules
1. **Before you change ANYTHING that already exists, prove it's actually wrong — against the
   NEWEST info, not the first thing you found.** If it was already right, leave it. When unsure,
   assume it's already correct. ([[newest-info-wins]])
2. **A fix goes in the PERSISTENT SOURCE — never only the generated/live copy.** OS: a **patcher**
   (+ memory + F:\Files), never only the build dir. PC: the **RetroBat template**
   (`system\templates\…`) and/or the **committed ES source** — never only the live
   `emulators\…\retroarch.cfg` or an uncommitted `es-build` edit. Test: "next launch / clean flash
   right now — is it still there?" ([[bake-and-save]])
3. **Never touch his settled/approved choices** — locked colors, approved names, the double-ax
   splash, his numbers — without him saying so. Some keys self-reset if touched (ES/RetroBat rewrite them).
4. **When you catch a value flipping back to an older state, STOP and find what set the CURRENT
   value before you overwrite it.** A "revert" is usually me resurrecting dead state off a grep hit,
   OR editing a live file that a template/regen immediately overwrites.

## The one-line test
Before overwriting anything that exists: **"Was this already correct — and am I editing the source
that PERSISTS (patcher / template / committed), not the live copy that regenerates?"** If it was
right, don't touch it. If I'm editing a live/generated file, find its source and edit THAT instead.
