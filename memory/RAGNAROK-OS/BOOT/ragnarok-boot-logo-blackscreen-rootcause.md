---
name: ragnarok-boot-logo-blackscreen-rootcause
description: Boot = pure black until the ES axes because the fire-logo splash was gated to FIRST BOOT ONLY; fixed to draw the logo every boot + hold until ES. Live units go in /storage/.config/system.d (/usr is read-only).
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-29T03:41:18.115Z
---

🟢 **ROOT CAUSE (found 2026-07-28) of task #1 "boot image missing / pure black until the axes":** `ragnarok-boot-progress` (the script that blits his fire logo via `/usr/bin/ragnarok-splash`) was gated to **first boot only**. Phase 0: once `/storage` mounts and `/storage/.config/.ragnarok-setup-done` exists, it `exit 0`s in ~350ms **without ever drawing**. So on every NORMAL boot the fire logo never painted → screen black from kernel handoff until ES's axes splash (`emulationstation --splash-image es-boot.png`). `console=tty0` being dropped (the black-streak fix) also killed the kernel's own fbcon logo, so nothing else covered the gap.

**THE FIX (2026-07-28):** draw the logo on EVERY boot + hold it until ES.
- `ragnarok-splash` with **NO ARGS = fire logo only, no progress bar** (main.c: `if (pct<0)` just blits the logo; `<pct> "<msg>"` adds the bar). So `logo() { ragnarok-splash; }`.
- Baked into **source**: `packages/ragnarok/ragnarok-bios/sources/ragnarok-boot-progress` — added `logo()` + an immediate `logo` call after the fb0 check, and on the normal-boot branch a bounded `while ! es_up && hc<600; do logo; sleep 0.5; done` instead of `exit 0`. Fire logo (embedded in the splash binary) is self-contained; panel = fb0 1024x768x32.
- **LIVE on his SD** (because `/` and `/usr` are **read-only squashfs** — can't edit `/usr/bin` live): `/storage/.config/ragnarok-boot-logo.sh` + unit `/storage/.config/system.d/ragnarok-boot-logo.service` (After=storage.mount basic.target, Before=emustation.service essway.service, WantedBy=ragnarok.target), enabled via symlink in `/storage/.config/system.d/ragnarok.target.wants/`. Verified: es_up detects ES (pidof/pgrep), service exits clean when ES up (never covers the menu). Deploy script: `rehearsal/deploy_boot_logo.sh`.
- Still black at the VERY first instant = the **u-boot layer** (his SD runs the RG52-Mini-dump u-boot `8b667457` which carries no logo) — NOT touched (u-boot swap black-screened worse, see [[ragnarok-power-charge-broken]]). Covering that needs u-boot work, deferred.

**🔑 REUSABLE FACTS:**
- **Live custom systemd units** on this device: drop the `.service` in `/storage/.config/system.d/`, enable by symlinking it into `/storage/.config/system.d/<target>.target.wants/` (ROCKNIX reads this path; `sshd` is enabled the same way). `/usr` & `/` are read-only squashfs — bake real changes into source; only `/storage` is writable.
- The active display service is **`essway.service`** (sway + ES). `emustation.service`/`weston.service` are inactive. `ragnarok.target` is active and Wants all the `ragnarok-*` boot services.
- Splash handoff rule still holds: never touch fb0 once `emulationstation` process appears (two owners = the 7/21 flicker bug). The hold loops all exit on `es_up`.

[[ragnarok-splash-handoff-and-font]] [[ragnarok-black-streaks-rootcause]] [[ragnarok-power-charge-broken]] [[ragnarok-first-image-and-open-items]]
