---
name: ragnarok-odins-blessings
description: "Mod Tools folder → renamed Óðins Blessanir | Odin's Blessings (owner-first like Ragnarǫks Reiði, PLURAL). Odin+ravens image is the folder art (follows the highlight); the 'Viking woman at the weapons table' is the surrounding Tools art, UNTOUCHED. DONE 7/25; trim + name-sparkle pending."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-26T00:38:39.226Z
---

# ✅ VERIFIED 7/25 night: the folder DISPLAYS and OPENS — closed
Wrap-count probe: Tools list shows **36 rows** (35 tools + the folder); entering it works — **11 rows inside** (10 boons + back). Shot `odin-inside.png` sent to him. The scare was REHEARSAL PLUMBING, not the OS: `esn_roms.py` rewrites system paths → rehearsal tools lives at `eshome/roms/modules` (NOT /storage/.config/modules), and `render_used.sh`'s prune was DELETING it ("modules" now in the USED keep-list) → ES logged `path does not exist` → I probed a system that wasn't loaded. Also: **`images/odin-blessings.jpg` was MISSING from misc/modules/sources/images/** (his all-systems walkthrough caught it) — restored 7/25 from `F:\Files\Ragnarok-Art\odin-blessings-source.webp` → jpg 1456×1088, in build source now.

## Rehearsal-puppetry survival kit (cost me ~2 hours)
- **Backgrounded ES dies when the wsl.exe call returns** — WSL tears down the session's process tree. `setsid nohup` in `start_es_tools.sh` = ES survives across commands.
- **ES has an HTTP API on :1234** (`/systems`, `/systems/<sys>/games`) — ground truth for what's loaded, no OCR ever. 404 = system not loaded.
- Keys need `xdotool key --window <id>` after `windowactivate` (Xvfb has no WM); z=OK x=back (B-confirms layout); Return=start(menu).
- Dummy empty .sh launch INVISIBLY (no screen change, no log) — "did the screen change" does NOT identify scripts.
- **Row-count by wrap-detection** (Down until the frame matches the first) beats OCR on the stylized list font.
- pkill patterns must live in script FILES — inline they match the caller's own cmdline and kill it (bit me 3× today).
- `ShowFoldersFirst` default true; `FolderViewMode` default "always"; `SystemData.cpp:240` hardcodes tools/music/ebook as non-game systems (setIsGameSystemStatus, runs AFTER the scan — doesn't block folders).

# 🏆 7/25 FULL eMMC INSTALL — DRESS-REHEARSED END-TO-END, ALL GREEN
Ran the REAL shipped script (sandboxed: loops for mmcblk, UI neutralized, /flash+/storage bound to mock SD) via `rehearsal/emmc_full_install_dryrun.sh`. **Every check YES**: chip SYSTEM byte-identical · MBR disk-ID + FAT serial regenerated (no mount conflicts) · extlinux boot=UUID AND disk=UUID rewired to the chip's own · STORAGE ext4 created · settings + WiFi carried · **SD OS files after self-delete: 0** · **GAMES byte-identical**. 
🔴 **The rehearsal caught a REAL bug the unit test missed**: Step 4 INTENTIONALLY rewrites the chip's extlinux.conf with new UUIDs → my byte-compare verify could NEVER pass on a real install (always refused). Fixed: SYSTEM/KERNEL byte-compared; extlinux.conf verified by *containing the chip's own new boot=/disk=UUIDs* (proves the rewrite landed — stronger check). Also: final `killall mpv` under set -e made a SUCCESSFUL install exit 1 when mpv absent → `|| true`. This is exactly why his "walk everything" rule exists. (WSL now has parted installed for the rig.)

# ✅ 7/25 eMMC SELF-DELETE — DRY-RUN-PROVEN then WIRED (his "check it through" flow, done right)
His spec: after eMMC install, DOUBLE-CHECK the chip, then delete the OS off the TF card leaving games. **Dry-run first** (`rehearsal/emmc_selfdelete_dryrun.sh`, loop-device mock disks): happy path = chip byte-identical → delete → 0 OS files left, games md5-identical; danger path = corrupted chip → verify catches → REFUSES, SD kept for retry. Also proven separately (`inuse_delete_test.sh`): vfat allows `rm` of the loop-attached in-use SYSTEM (rm exit=0; space frees at poweroff). **Then wired** into `virtual/emulators/sources/MOD_TOOLS/Innset Ragnarök á ᛖᛗᛗᚲ (EMMC Install).sh` (Step 5, after settings-copy, after `trap - ERR`, before the success banner): mounts ${DST_DISK}p1 RO → `cmp -s` SYSTEM/KERNEL/extlinux.conf/*.dtb against /flash → only on PERFECT match remount /flash rw + rm the OS files (SYSTEM last); any doubt → skip with a retry message. Games partition never touched. bash -n OK. Raw bootloader sectors stay on the SD (files-only delete — invisible, harmless).

# ⚔️ 7/25 KILL ORDER EXECUTED — dead-weight emulator launchers
His words: "kill all those emulators, we do not need them, they do not work on this system or I don't want them." Status per launcher on RK356X: **CEMU / RPCS3 / Xemu / BigPEmu / Dolphin = never installed** (Snapdragon-only case blocks — the rehearsal showed them only because dummy files were created for every gamelist path); **AetherSX2 = already RAGNAROK-CUT**; **MelonDS = was the ONE really shipping → RAGNAROK-CUT 7/25** in the RK3399|RK3566|RK356X|RK3588 block of `virtual/emulators/package.mk` (bash -n OK). Drastic stays his NDS default; the retroarch melonds/desmume CORES stay as game-picker fallbacks. NOT covered by the order (still present, pending his word): Mount NFS, cloud backup/restore, Moonlight, qterminal, Scan ScummVM/id Tech, HATARISA, SkyEmu launcher.

# 🕊️ ODIN'S BLESSINGS  (was "Mod Tools" — he called that name lame)

**DONE 2026-07-25:** the `MOD_TOOLS` folder in the Tools gamelist (`packages/misc/modules/sources/gamelist.xml`) got an added `<folder>` element:
- **name = `Óðins Blessanir | Odin's Blessings`** — owner-FIRST to match Ragnarǫks Reiði (he caught me flipping it: "why blessings before Odin"), PLURAL *blessanir* ("it was always supposed to be blessings"). Renders in the same bilingual fonts + gold as every other entry (theme does that).
- **image = `./images/odin-blessings.jpg`** (1456×1088) — HIS pasted art: **Odin + the two ravens Huginn/Muninn on his shoulders, one eye, hand raised over a crowd looking up** (his image "2", picked over the staff+longship "1"). Source webp: `F:\Files\Ragnarok-Art\odin-blessings-source.webp`. Extractor: `rehearsal/extract_odin.py` (grabs pasted images from the session .jsonl).
- **Art behaviour (his exact ask):** the folder art *follows the highlight* — Odin fills the panel while you're on/in Odin's Blessings, and the surrounding **"Viking woman at the weapons table"** Tools art returns automatically when you back out. I did NOT touch the weapons-woman; it's the folder's own `<image>` (native ES md_image) doing the swap. gamelist.xml verified VALID XML.

**Contents (the boons):** eMMC Install / Backup / Restore (the backup is already inside), Battery Size, Offline Update — PLUS niche ones: PortMaster Fix, Bezels, SDL controller-db, YabaSanshiro reset, Drastic reset.

**✅ REORG DONE 2026-07-25:** all driven from `packages/virtual/emulators/package.mk` (the `install_script "PATH"` arg = the install folder; source scripts in `virtual/emulators/sources/MOD_TOOLS/`) + the gamelist. Script `rehearsal/reorg_tools.py` (backups `*.bak-portmaster`).
- **PortMaster DELETED entirely** (he was emphatic — "who the fuck actually uses it"): dropped from the RK356X `PKG_EMUS` list (line ~66), the `### PC Ports` block (add_emu_core ports portmaster + add_es_system ports) removed, the Fix installer cut, both gamelist buttons (Start PortMaster + Fix) gone. Package `apps/portmaster` left on disk but no longer built/installed.
- **Bezels CUT** (installer + gamelist entry + source script).
- **SDL / Drastic / YabaSanshiro MOVED to the top of Tools** (out of Odin's Blessings) — "they're just resets": install_script path `MOD_TOOLS/X`→`X`, source scripts moved up, gamelist `<path>` repointed to `./X.sh`.
- **Odin's Blessings now = 10 system boons:** Offline Update, eMMC Install/Backup/Restore, Battery Size, Battery Calibration, TV Calibrate, Format Game Card, Archive Downloader, Install ROM Dirs & BIOS. package.mk `bash -n` OK, gamelist XML valid.

**🟡 STILL PENDING HIS GO:**
- **NAME SPARKLE** — he wants the NAME itself to be the *brightest, special-shine* thing in the menu ("Odin's light from the heavens"). Not built — the Odin image carries the shine for now; a glowing wordmark / per-entry text glow is the future polish.
- Image **"1"** (Odin + carved staff + longship + dawn) is his OTHER candidate — earmark for a splash / other spot, don't waste it.

Links: [[ragnarok-menu-picture-rule]] [[ragnarok-menus-COMPLETE-SPEC]] [[ragnarok-performance-modes]] [[ragnarok-option-menu-art]]
