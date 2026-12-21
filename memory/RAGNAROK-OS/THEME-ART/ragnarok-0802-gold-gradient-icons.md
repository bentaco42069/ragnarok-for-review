---
name: ragnarok-0802-gold-gradient-icons
description: "8/2 marathon (4am–noon) — what's DONE+baked, the LIVE-but-needs-persist bits, the deploy method, and the GOLD-A future task Cole chose. Read before touching status-bar/description/icon gold."
metadata: 
  node_type: memory
  type: project
  originSessionId: 64fb6be0-ea95-4e11-b99a-986e1679a110
  modified: 2026-08-02T18:52:07.579Z
---

8/2 ~4am–noon marathon. Cole (4am→11:33) got EVERY reverted item clawed back. Root cause of all reverts = build-dir-only edits get wiped on clean rebuild; only patchers survive. See [[ragnarok-blackbar-folderart-BAKED]].

## ✅ DONE + BAKED (survives a clean flash)
- **Black bar** (Install ROM/BIOS row rendered solid black): the shrink in `TextListComponent.h` shrank the long row tiny → its 2px outline merged to a black fill. Fix = DON'T shrink, render full-size. Baked in `ragnarok-fix-everything.py` §6 (now injects no-shrink). Cole confirmed fixed.
- **Odin/Rage folder pictures swapped**: baked in NEW patcher `ragnarok-folder-art.py` (wired in package.mk after fix-everything): (1) `DetailedContainer.cpp updateDetailsForFolder` — folder with its OWN image shows THAT + `onShow()`, returns before child-montage; (2) `ISimpleGameListView.cpp createParentFolderData` — you-are-here row = current folder (`mCursorStack.top()`), name + image, not parent/logo. Cole confirmed proper.
- **Metallic gold gradient** ("gradient like everything else"): `apply-glossy-text.py` `renderGlossyTextCache` now LUMINANCE-GATED — lighten top 0.38, darken bottom 0.16 ONLY when lum>130 (bright gold/white); dark text (selector 9C6B10, menu 12161C) stays flat → NEVER blacks out. Baked. This is what gives visible gradient on the status bar without re-breaking the blackout.
- **Gold match**: description + game-count (systemInfo) were HARDCODED `FFCE3A` (orange-gold) in `11/horizontal_details.xml` while everything else = `FFE066`. That was the "still orange" complaint. Fixed to FFE066. `clockcolor` FFCE3A→FFE066 too. Baked in build source (artflix.xml/alekfull.xml clockcolor + horizontal_details.xml). **His base gold = `FFE066`** (cgamelisttext/cgdescription/clockcolor). Menus/help/grid still `FFCE3A` (untouched — not the complaint).

## ✅ NOW BAKED + REBOOT-SAFE (was live-only; fixed 8/2 pm — DON'T redo)
- **horizontal_details description gold** (FFE066): baked to source `11/horizontal_details.xml` ✓ AND boot-persisted — `/storage/.config/autostart/theme-hdetails-mount.sh` binds `/storage/ragnarok-horizontal_details.xml` every boot. (theme FS is READ-ONLY squashfs, hence the bind.)
- **Icon brightening** (deep stop `#8A6E1F → #FFE066`): BAKED to source — 14 files: `art/wifi.svg` + wifi-1/2/3, bluetooth.svg, ssh-bars.svg, ssh-idle/ssh-active/bluetooth-active.svg, `helpicons/battery=*.svg`. AND boot-persisted — `/storage/.config/autostart/rag-persist-binds.sh` binds every `/storage/ragnarok-icons/*` (13) each boot. Live-swap copies at `/storage/.config/ssh-status/` also brightened. Cole LOVED it.
- **foot font 36 + dpi-aware=no**: baked to source `packages/wayland/util/foot/config/foot.ini` + boot-persisted via `rag-persist-binds.sh`.
- **bluetooth-off stays dark** `#B7810D` = intentional OFF state (bright=ON). Do NOT "fix".
- Full archive saved to `F:\Files\Ragnarok-0802-COMPLETE\` (patchers, source-changed, device-scripts, storage-sources, es-newbuild, `MASTER-0802.md`).

## 🚀 DEPLOY METHOD (proven this session)
- Build ES: `su builder -c 'bash /home/builder/rag-inc-build.sh'` (MUST run as `builder`, NOT root — build hard-blocks root). Incremental (~20s). Binary → `build.ROCKNIX-RK356X.aarch64/build/emulationstation-master/emulationstation`.
- Deploy: scp binary → `/storage/es-newbuild.new`; run `deploy2.sh` = stop essway → drop ALL stale binds on `/usr/bin/emulationstation` (a prior bind pins the OLD inode → new push shows nothing unless you umount first!) → cp over `/storage/es-newbuild` → `nsenter -t 1 -m -- mount --bind` fresh → start essway → verify md5. Current live binary md5 `f7d010ec` (the gated-gradient build). ES service = **essway.service**. grim needs `XDG_RUNTIME_DIR=/var/run/0-runtime-dir WAYLAND_DISPLAY=wayland-1`.

## 🎨 GOLD-A FUTURE TASK (Cole CHOSE this; shelved to do properly)
Cole wants ONE gold everywhere = **Gold A = `#FFE9A6`** (bright champagne, the ICON gold, keeps a metallic gradient) + **BLACK OUTLINE on everything**. Three golds existed: icons `#FFE9A6`, text `#FFE066`, pop-up wordmark `#CCC8A3` (dull olive = the wrong outlier). My naive swap of text vars FFE066→FFE9A6 looked WRONG/inconsistent (only paled clock/desc/%, not tiles) → REVERTED to FFE066. Redo properly:
1. Unify ALL gold text to render like A (icons) — needs care (glossy on already-light FFE9A6 may wash; maybe adjust base+glossy together).
2. **Black outline**: status-bar text (clock/date_display/dt_divider/batteryText in theme.xml) have `glowSize 0` → set `glowColor 000000FF` + `glowSize 2` (theme.xml READ-ONLY → /storage copy + bind). description/systemInfo already outlined.
3. **Icon outlines**: add black stroke to the icon SVGs.
4. **127 pop-up wordmarks** → regenerate at Gold A + black outline via `regen_console_popups.py` (see [[ragnarok-popups-highres-regen]]) — the big batch.
5. Bake ALL + boot-binds so it can't revert.
Selector `9C6B10` darkness-3 highlighter HELD and is CORRECT — do NOT touch it (Cole confirmed). Bright words make it pop more (his point).

## ✅ Install ROM/BIOS tool — FIXED 8/2 (awaiting Cole's click-test)
Tool = `MOD_TOOLS/Setja Upp ROM Möppur og BIOS (Install ROM Directories and BIOS).sh`. TWO real bugs:
1. **Trap/no-exit**: it launched gptokeyb with `-c /opt/inttools/keys.gptk` which DOESN'T EXIST → controller unmapped → couldn't dismiss the `dialog` msgbox → stuck. (Freed him mid-session via `pkill -f "Setja Upp ROM"; pkill -x foot`.)
2. **SD never detected**: detection used `lsblk` which returns NOTHING on this device; also a sed bug `mmcblk1p2`→`mmcblk1p` broke OS-protection.
FIX (fixed script at `/storage/.config/ragnarok/install-rom-bios-fixed.sh`, deployed to the live MOD_TOOLS path): (a) self-provisions `/storage/.config/gptokeyb/ragnarok-dialog.gptk` (a=enter, b=esc, dpad=arrows, start=enter, back=esc) + kills gptokeyb + `clear` on EXIT/INT/TERM → ALWAYS a way out; (b) detects cards via `/sys/block` (excludes OS disk `mmcblk1` + internal eMMC `mmcblk0`, which has boot0/boot1); (c) fixed protection sed. Device layout: `mmcblk0`=eMMC(3.7G), `mmcblk1`=250G card (p2 `/storage`, p3 240G exfat games at `/storage/roms`). No separate game card in .73 now → correctly shows "no card, press A to close" (dismissable now).
PERSIST: `tools-fixup.py` (`fix_rombios_script()`) re-copies the fixed script after 001-sync-modules each boot (reboot-safe). BAKED to build source `packages/misc/modules/sources/MOD_TOOLS/...sh` (flash-safe). ⚠️ tools-fixup.py itself is NOT in build source (device-only) — but flash ships the fixed .sh directly, so fine.

## ✅ FIRST-BOOT BIOS SEEDER — real bug FIXED 8/2 (Dreamcast etc. were BIOS-less)
BIOS SHIPS fine (`/usr/share/ragnarok/bios`, 539 files incl. `dc/dc_boot.bin`). But installed `/storage/roms/bios` had only **105 files, no `dc/`** → Dreamcast/most systems had NO bios. ROOT CAUSE: ROMs/BIOS live on a SEPARATE partition (`mmcblk1p3` exfat @ `/storage/roms`) that mounts LATER than `/storage`. The seeder `/usr/bin/ragnarok-bios-install` only waited for `/storage`, so it copied before `/storage/roms` mounted → files hidden under the mount → then set the done-marker unconditionally → never retried. FIXED live: `rsync -r --ignore-existing /usr/share/ragnarok/bios/ /storage/roms/bios/` → 644 files, dc/dc_boot.bin present. FIXED at source (`packages/ragnarok/ragnarok-bios/sources/ragnarok-bios-install`): now waits for `/storage/roms` mount (fallback /storage if not separate) + only sets `.ragnarok-setup-done` when `present>=total` (retries next boot if short). flycast looks in `bios/dc/` (present). See [[gamecard-bios-state]].

## CARD SIZE CORRECTION (Cole 8/2)
He has **512GB + 256GB** SD cards, NOT a 378GB one — "378" was a GAME COUNT. Old note [[bentaco-which-card-is-which]] "GameCard 476GB=378GB" is wrong on the number; identify cards by content, not size claims.

## 📋 PUNCH-LIST added 8/2 pm (Cole said DON'T jump, just log — do over time)
- **Main-menu version/"Ragnarök"** (ACTIVE): version number is RIGHT everywhere (Tools/Library/Dreamcast/Last Played + all carousel emulator pop-up windows, with outline — Cole loves it) EXCEPT the MAIN MENU. Something ("Ragnarök") keeps COMING BACK in the main menu — fix it AND find why it reverts, keep it gone. (H/footer-final was baked; main-menu ragApplyBottom still wrong.)
- **"Game List Update" button in wrong menu**: it's under Game *Settings*; Cole wants it moved to Game *Collection* Settings.
- **Live-translation popup text small AGAIN** — foot font may have reverted/gone down (build source foot.ini is size=24 but live /storage was set 36 — inconsistent; reconcile).
- **File Manager FAILS**: launch → black window → tiny words top-left → big gold "File Manager failed" → closes to Tools. Functional bug.
- **Remove ._ Files button dead**: click → window with very small text → closes. Not working.

## 📋 PUNCH-LIST added 8/2 (Cole said DON'T jump, just log)
- **Main-menu version number** — size it properly (still not right inside the main menu).
- **Main-menu / settings text too small** — ALL the settings items, BOTH sides (Norse + English), bump the font size *a little* bigger (just enough to read comfortably — NOT much bigger).
- **Tools bottom setting** — "get the perfect one like I told you before" (the setting/footer at the bottom of Tools). Needs his clarification on exactly which — don't guess.
- **Systemic dialog width audit** — bumped foot font to size 22 means other Tools' 74-col `dialog` boxes may clip on the right; narrow ALL tool dialogs to ~54 cols (only ai-translate + ROM/BIOS done so far).
- **Live translation on standalones** — RetroArch AI service (Select+Y) is RetroArch-core ONLY; Dreamcast/PSP/DS (standalone) not covered. If he wants translation there too = separate framebuffer-OCR-overlay build.

## Separate button — "Install Ragnarök over eMMC"
DIFFERENT from the ROM/BIOS (game-card) button. It installs the OS onto the internal eMMC (over the stock 4.7 OS) AND is supposed to wipe the OS off the bundled SD. STILL not working — separate task. eMMC=`mmcblk0` (never blanket-wipe, charging lives on its bootloader — see [[ragnarok-emmc-never-wipe]]).
