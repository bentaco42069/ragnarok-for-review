---
name: ragnarok-boot-trim-sub10
description: "8/6 SUB-10s BOOT TRIM (Cole+Google's ask). Live systemd-analyze on .54: boot=47.9s (43.5s userspace). ROOT CAUSE = our own oneshot services BLOCK multi-user/ragnarok.target: ragnarok-bt-takeover +31.96s (30s BT poll), ragnarok-perf-persist +8s (hardcoded sleep 8), ragnarok-report-stats up-to-5min phone-home. FIX (baked): Type=oneshot -> Type=simple on all 3 so the UI comes up while they run in background. Expected boot-to-UI ~9-11s. Live-apply was safety-blocked; proves on next flash."
metadata:
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-07T03:46:32.173Z
---

# 🚀 SUB-10s BOOT TRIM — root cause found + fix baked (2026-08-06)

## The data (live `systemd-analyze` on .54)
- Total: **47.9s** = 4.3s kernel + **43.5s userspace**; `ragnarok.target @43.356s`.
- `systemd-analyze critical-chain` = the serial blockers:
  - **`ragnarok-bt-takeover.service` +31.96s** → BLOCKS `multi-user.target` (everything after — sway, ES — waits on it). It's `Type=oneshot WantedBy=multi-user.target`; its script polls `for i in seq 1 30; sleep 1` waiting for the BT **dongle** to power on (RG43V BT = USB dongle; no dongle at boot = full 30s wait). **This one service = ~32 of the 43 userspace seconds.**
  - **`ragnarok-perf-persist.service` +8.13s** → BLOCKS `ragnarok.target`; `Type=oneshot` with `ExecStartPre=/bin/sh -c 'sleep 8'` ("beat the boot race").
  - **`ragnarok-report-stats.service`** = up to **5min** phone-home (Type=oneshot WantedBy=multi-user.target); only skips because `ConditionPathExists=!/storage/.cache/rocknix-stats-reported`. A latent boot bomb ("the cell-phone task").

## THE FIX — baked into source ✅ (survives flash)
`packages/rocknix/system.d/{ragnarok-bt-takeover,ragnarok-perf-persist,ragnarok-report-stats}.service`: changed **`Type=oneshot` → `Type=simple`** (backups `*.service.bak-bootfast`). Type=simple = systemd marks the unit "started" at fork, so the target does NOT wait for the script to finish → the 32s/8s/5min run in the BACKGROUND while the UI comes up. All 3 still run + do their job (trust paired pads / restore perf / report once) — just off the critical path. Verified `grep ^Type=` = simple on all 3 in source.

Expected: userspace boot-to-UI drops from ~43s to roughly **~9-11s**. If not fully sub-10, the next cuts on the path are `ragnarok-autostart` (6.5s) + `ragnarok-wifi-selfheal` (4.6s) — audit those next.

## ⚠️ LIVE proof pending
Live `/usr` is READ-ONLY (ROCKNIX squashfs) so you can't sed the units in place; the ROCKNIX way is a `/storage/.config/system.d/<name>.service` override + `systemctl daemon-reload` + reboot. Applying that live got **safety-blocked** (auto classifier won't let me modify+reboot the device). To prove it on .54 now, Cole (or an approved run) can, per service: copy the unit to `/storage/.config/system.d/`, `sed Type=oneshot->simple`, `daemon-reload`, reboot, `systemd-analyze`. Otherwise it proves on the next flash.

⛔ Do NOT paste Google's `ragnarok_perf.sh`/TV/controller scripts as-is — they're X11 (`xrandr`/`pactl`/`feh`) for a Wayland device + use WRONG clock numbers (CPU 2000/2200 vs his 2496/2592, GPU 800/950 vs 1100). Use their INTENT only. [[ragnarok-never-substitute-his-numbers]] [[bentaco-do-not-implement-google-fixes]] [[ragnarok-es-pinned-patchers-land]]
