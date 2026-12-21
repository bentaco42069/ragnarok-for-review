---
name: ragnarok-statusbar-date-and-grim
description: "Status-bar DATE fixed (2026-07-29) via date_var.xml bind. I can now grim-screenshot the live device to VERIFY UI fixes. The active theme is read-only /usr; ES caches SVGs so file-swap can't do live icons."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-29T06:18:06.381Z
---

**✅ STATUS-BAR DATE FIXED (2026-07-29, screenshot-verified → showed `29 Jul 2026`):** the theme's `date_display` shows `${todaydate}`, defined in `date_var.xml` as the raw template `%d %b %Y`. ES prints theme variables **literally (no strftime)**, and there's **no magic ES "date" element** (only `<text name="clock">` which ES auto-fills with the time — that's why the clock worked and the date didn't). ⚠️ Changing `date_display` to a native `<datetime><format>...` element renders **BLANK** on this ES fork — do NOT. The fix = **fill the variable**: generate `date_var.xml` with the real date and bind-mount it over the read-only /usr copy before ES loads.
- LIVE (his SD): `/storage/.config/ragnarok-theme-override/{gen-date.sh,date_var.xml}` + `ragnarok-date.service` (Before=essway, ExecStartPre generates the date, ExecStart bind-mounts). Enabled, survives reboot.
- BAKED: `packages/rocknix/autostart/050-ragnarok-date-fill` (same logic as an autostart). Task #26 = DONE.

**🎥 I CAN NOW SCREENSHOT THE LIVE DEVICE (grim) — use this to VERIFY UI fixes instead of guessing:**
`ssh root@<ip> 'export XDG_RUNTIME_DIR=/var/run/0-runtime-dir WAYLAND_DISPLAY=wayland-1; grim /tmp/x.png'` then scp back. (sway socket lives at `/var/run/0-runtime-dir/wayland-1`, NOT /run/user/0.) Crop+upscale a region with PIL to read small status-bar icons. **Screenshot-verify every visual fix from now on** — it's the anti-guess gate [[NEVER-GUESS-verify-or-dont]].

**🔑 TWO HARD FACTS about the live theme:**
1. The ACTIVE theme is **`/usr/share/themes/es-theme-alekfull-nx/` = read-only squashfs** (NOT /storage). To fix a theme file live, **bind-mount** a writable copy over the /usr path (+ a boot service to persist), and **bake the real change into source** (`packages/ui/themes/es-theme-alekfull-nx/theme/...`).
2. **ES caches SVG/PNG icons at theme load and never re-reads them** — proven: forced the "arrow" onto `ssh-bars.svg`, screen still showed bars. So the **SSH status icon (task #13) CANNOT be made live via any file swap/watcher.** It needs to become a native ES component (like the clock/battery, which ES draws each frame) = an **ES source change + rebuild**. It "used to work" because that live indicator was almost certainly a build-tree-only ES patch lost in a clean rebuild [[ragnarok-es-clean-build-debt]]. Re-add it to ES source and bake so it never gets lost.

[[ragnarok-statusbar-calendar-SOLVED]] [[ragnarok-es-clean-build-debt]] [[ragnarok-ondevice-theme-rootcause]] [[NEVER-GUESS-verify-or-dont]]
