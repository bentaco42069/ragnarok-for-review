---
name: ragnarok-game-transfer-and-store
description: "How Cole gets games onto the handheld: LIVE Samba drop-share + auto-sorter (working 2026-07-29). Archive Downloader = messy. RGE box = the Batocera Content Downloader, LOCKED (missing batocera-store helper) — pending real build."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-29T05:46:12.120Z
---

**Goal:** easy way to get games onto the RG43V (so he can then test Thor the Calibrator on real ROMs).

**✅ LIVE + WORKING (2026-07-29) — network drop + auto-sort:**
- **Samba share** enabled on the device (was installed, services were disabled). From his PC: `\\192.168.68.73` or `\\RAGNAROK`, **user `root` / pass `ragnarok`** (set via smbpasswd; guest also allowed but Win11 blocks guest, so use the login). Port 445 reachable from his PC (verified). Config = `/storage/.config/smb.conf` (shares: **Drop-Games-Here** → /storage/roms/downloads, **roms** → /storage/roms).
- **Auto-Sorter** = `/storage/.config/modules/ragnarok-autosort.py` (source master: `rehearsal/ragnarok-autosort.py`). Routes each ROM to the right `/storage/roms/<system>` using the OS's OWN `es_systems.cfg` extension map. Zips/7z routed by the INNER file's extension; variant overlaps (nes/nesh, gb/gbc) → canonical console; **ambiguous disc images (.chd/.cue/.bin/.iso) → `downloads/unsorted`** (no wrong guesses; a system-named parent folder is used as a hint). SAFETY: only touches real ROM files (leaves gamelists/art/saves), skips files modified <5s ago (mid-copy), skips already-correct files. Verified end-to-end (dropped test .nes → landed in roms/nes).
- **Auto-fires on drop**: systemd `ragnarok-autosort.path` watches the inbox → `ragnarok-autosort.service` (sleep 8 + sorter --go). Enabled in `/storage/.config/system.d`. After a drop, restart ES / reboot to see games. ⚠️ NOT yet baked to build source — these live on the SD only.

**⚠️ Archive Downloader** (`Niðurhal Skjalasafns (Archive Downloader).sh`): now CONNECTS (cert fixed, see [[ragnarok-curl-cacert-rocknix-mismatch]]) but the archive.org search surfaces messy collections (tosec-main = 3109 files, romsets, "delta-skins") not clean single games — clicking many items = "no recognized files" → blink/nothing. He finds it useless. Also its system-picker dialog renders tiny (console-font size). Low priority.

**🎯 "RGE box" = the Batocera Content Downloader** (hold-a-button box on the stock eMMC EmuELEC 4.7 that shows game sections). ROOT: it's the compiled ES feature **`GuiBatoceraStore`** — present in BOTH the eMMC ES and Ragnarök's ES. It's **LOCKED/hidden in Ragnarök because the helper script `batocera-store` (list/install/refresh/update) is NOT installed** — ES hides the Content Downloader menu item when that helper is missing. The helper is NOT on the eMMC in copyable form either (vendor wired their own store backend + game server). Repo default = `https://updates.batocera.org` (reachable now = 200). **TO BUILD (the "real RGE box", a project he approved):** port/recreate `batocera-store` helper (+ `batocera-es-swissknife`) so ES surfaces the Content Downloader, and point it at a repo that actually serves GAMES (Batocera's own store is mostly themes/bezels/ports). eMMC mounted read-only at `/tmp/emsys` (SYSTEM squashfs) + `/tmp/emmc5` (storage) for reference — NEVER write the eMMC.

[[ragnarok-curl-cacert-rocknix-mismatch]] [[ragnarok-auto-calibrator]] [[ragnarok-romfolder-button]] [[ragnarok-emmc-never-wipe]]
