---
name: ragnarok-ondevice-theme-rootcause
description: "Why a fresh Ragnarok flash boots GRAY not gold, the fix, and the live-SSH debug workflow on the RG43V"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T19:30:40.011Z
---

**2026-07-27, first real flash of the finished image. Everything rendered GRAY/black (stock `es-theme-art-book-next`), not his gold Artflix.** Not a bad image — a findability bug.

## ROOT CAUSE (the whole "everything went gray/black" bug)
His gold theme ships to **`/usr/share/themes/es-theme-alekfull-nx`** (2169 files, all present). But ES only searches its OWN themes dir `/storage/.config/emulationstation/themes/`, which firstboot (`userconfig-setup`) populated with just the stock `system-theme -> es-theme-art-book-next` symlink. So ThemeSet=alekfull-nx was set but **unfindable** → ES silently fell back to the gray stock theme. There is NO theme-load error in the log; it just falls back.

**FIX (baked):** `packages/sysutils/systemd/scripts/userconfig-setup` now loops `for _ragtheme in /usr/share/themes/es-theme-*` and symlinks each into `/storage/.config/emulationstation/themes/`. Combined with `packages/rocknix/autostart/003-ragnarok-theme-once` (already sets `ThemeSet=es-theme-alekfull-nx` + `subset.systemview=Default Artflix`), a fresh flash now boots straight into his gold Artflix theme. That 003 subset key is NOT stale — lang files confirm `subset.systemview` is a real subset. Default lock = DONE.

## LIVE-SSH DEBUG WORKFLOW (how I fixed it on his running device — his favorite way to work)
- Device: **`192.168.68.97`** (DHCP moved it off the old .88), `root` / `ragnarok`, SSH already open (persisted in /storage from an old install). Always run SSH from a **script file**, never inline `wsl bash -lc` (eats `$VARS`).
- **ES log is `/var/log/es_log.txt`** (+ `.bak`, `messages`) — NOT `/storage/.config/emulationstation/`. scp it down, don't cat over ssh.
- **Screenshots:** `grim -t png` with `WAYLAND_DISPLAY=wayland-1 XDG_RUNTIME_DIR=/var/run/0-runtime-dir` (from ES pid's /proc/PID/environ). Compositor is **sway** (`essway.service`). scp the png down + Read it.
- **Restart ES:** `systemctl restart essway.service` (~25s to come back).
- **To edit the theme live:** replaced the `/storage/.config/emulationstation/themes/es-theme-alekfull-nx` symlink with a hybrid dir — real `theme.xml` + real `11/`, symlinks to read-only `/usr/share/themes/...` for everything else. Edit + scp + restart to iterate.
- **ES reads `es_systems_lite.cfg`, NOT `es_systems.cfg`** for system names. `apply-norse-names.py` fixes paren names (`Bøker (eBooks)`→`Bókasafn / Library`) but the build only ran it on one file — must run on BOTH.

## Live fixes done this session (ALL mirrored into build source)
glow 3→1 on rag_sysname (theme.xml, gold carousel name); controller opacity 0.80→0.62 (`11/horizontal_details.xml`); paren→slash names via apply-norse-names on both es_systems files; userconfig-setup theme symlink; charging confirmed FAST (6→56% while working — the max_input_current=2000 tuning; 0% earlier was dead-battery fuel-gauge relearn, NOT a charging bug).

## Still pending (fixing autonomously)
missing Performance Sliders .sh (MOD_TOOLS/RAGE); Kodi + Ragnaröks Reiði off the carousel; theme picker findable; delete accidental `idtech`; trim stock Tools (PortMaster/Flycast/dupe PSP/gamepad test/Drastic/Yaba); date_var.xml shows literal `%d %b %Y` (needs a boot date-writer service — theme is read-only so it never gets filled); consent-gate sticky exit; language picker visibility; charge-while-off + plug-in-auto-powers-on. See [[ragnarok-first-image-and-open-items]] [[ragnarok-sliders-norse-and-permanence]].
