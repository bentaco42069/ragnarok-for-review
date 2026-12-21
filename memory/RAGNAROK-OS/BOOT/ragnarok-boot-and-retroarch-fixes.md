---
name: ragnarok-boot-and-retroarch-fixes
description: "2026-07-29: fixed the boot BLACK SCREEN (sway solid-black bg -> axes image), the 48s->~17s boot (BT service 30s block -> background), and the 'RetroArch changes never save' (config_save_on_exit was false)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-08-04T05:13:04.458Z
---

**All live on his SD (2026-07-29). Take effect on next reboot; not yet re-verified by an actual reboot — measure boot time + confirm no black when he reboots. Bake to source after verifying.**

**🖤 BLACK SCREEN during boot (the "black section that takes over before the axes"):** ROOT = `/storage/.config/sway/config` line 5 was `output DSI-1 bg #000000 solid_color` — sway paints **solid black** during the gap between the boot-progress splash ending and ES drawing. FIX = point it at the axes image: `output DSI-1 bg /storage/.config/emulationstation/resources/es-boot.png fit #000000` (backup at `config.bak-preblackfix`). Now sway shows the axes through the whole handoff → ES's es-boot.png lands on top → seamless, no black. The AXES (es-boot.png) are what he loves — don't change them. **✅ BAKED TO SOURCE 8/4:** the black bg was written each boot by `packages/wayland/compositor/sway/autostart/111-sway-init` L126 — changed there to `bg /usr/config/emulationstation/resources/es-boot.png fit` so a clean flash ships the axes bg directly (the /storage `ragnarok-swaybg-fix.service` sed-hack is now redundant). See [[ragnarok-boot-blackgap-splash-handoff]]. NOTE: this is only the solid-black-bg half; a separate ~2s boot black is still open there.

**🐌 BOOT TOO SLOW (48.3s: 4.7 kernel + 43.6 userspace):** ROOT = `ragnarok-bt-takeover.service` ate **31.8s** — its script `/usr/bin/ragnarok-bt-takeover` loops `for i in seq 1 30; sleep 1` waiting for the BT adapter to power on, and it's `oneshot` + `WantedBy=multi-user.target` so it **blocks the whole boot**. FIX = drop-in `/storage/.config/system.d/ragnarok-bt-takeover.service.d/nonblock.conf` that reruns it via `systemd-run --unit=ragnarok-bt-reconnect --no-block --collect /usr/bin/ragnarok-bt-takeover` → the service returns instantly, the 30s reconnect runs as an independent background unit. Controllers STILL auto-connect; boot no longer waits. Expected ~48s -> ~17s. (⚠️ this does NOT change any button mapping — he was furious thinking I touched controls; be explicit it's boot-timing only.)

**🎮 "RetroArch changes NEVER save" / thought I swapped his A/B:** ROOT = `config_save_on_exit = "false"` in `/storage/.config/retroarch/retroarch.cfg` — RetroArch threw away every menu change on exit, so his remaps/hotkeys never stuck. FIX = set `config_save_on_exit = "true"`. He CONFIRMED after: hotkeys, save/load state, triggers, A/B all working right now. Also set (all screen-related, he asked): `video_scale_integer = "false"` (integer scaling OFF for all games — he kept trying to save this), `video_crop_overscan = "false"` (stops games cropping themselves). His per-game overrides live in `/storage/.config/retroarch/config/Snes9x/*.cfg` (from his game card) — only ever strip/edit the ONE line you mean, never the whole file.

⚠️ **Screenshot-verify boot** isn't possible with grim (it's pre-ES), so verify boot via `systemd-analyze` after a reboot. grim works ONLY once ES/sway is up: `XDG_RUNTIME_DIR=/var/run/0-runtime-dir WAYLAND_DISPLAY=wayland-1 grim /tmp/x.png`.

[[ragnarok-splash-handoff-and-font]] [[ragnarok-statusbar-date-and-grim]] [[ragnarok-black-streaks-rootcause]] [[ragnarok-power-charge-BROKEN]]
