---
name: ragnarok-0804-power-drain-measured
description: "8/4 MEASURED on hardware (.70 test device) the real screen-off/idle power drain breakdown — overturns Google's AND my own theories. The drain is RK915 WiFi (~114mA), NOT the render loop (~0mA). Smart-wifi screen-off BAKED into ragnarok-fake-suspend source. Use rfkill NOT ip link for RK915."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T20:56:38.103Z
---

# 🔋 POWER DRAIN — MEASURED breakdown (2026-08-04, on real hardware)

Cole: "battery draining, fix it." Measured each subsystem's mA on the **.70 test device** (disposable V Pro) by toggling one thing at a time and reading `current_now` (3-sample avg, 2s settle). Results **overturn Google's theory AND my assumptions** — measure, don't parrot.

## THE MEASURED NUMBERS (baseline .70 = ~540mA screen-on @ 40% bright)
| Lever | Saved | Verdict |
|---|---|---|
| **WiFi interface DOWN** | **~114 mA** | 🎯 THE REAL DRAIN — biggest controllable |
| Backlight fully OFF (bl_power) | ~30 mA | small (even at 40% bright) |
| Freeze ES + sway (the "render loop") | **~0 mA** | ❌ Google's "invisible render 350-500mA" is WRONG. VOP stayed ACTIVE regardless. |
| CPU powersave + park cores 1-3 | ~12 mA | negligible |
| GPU/DMC devfreq → powersave | ~0 mA | no-op (DDR blob-pinned @4266) |
| **Hard floor (all off)** | **~390 mA** | DDR-4266 + SoC — CANNOT cut at runtime; needs real suspend or shutdown |

- On **.54** (main, 216/255 bright, heavier theme) baseline is ~720mA — higher = brighter screen + heavier-theme ES CPU (25%). Same physics.
- **WiFi power-SAVE mode (`iw set power_save on`) saved only ~5mA** — RK915 ignores it. Only DOWNING the radio saves the 114mA.

## ⚠️ RK915 toggle: use `rfkill`, NOT `ip link`
`ip link set wlan0 down/up` **desyncs the RK915 SDIO host** — my .70 test did this and it took **sshd down** (pings, SSH refused). Google warned this; confirmed. Use `rfkill block wifi` / `rfkill unblock wifi` for the radio toggle.

## ✅ Live WiFi icon source (the reverted "bars not live" fix)
- `/proc/net/wireless` link quality = **0** on RK915 (why the tier icon never moved).
- **`iw dev wlan0 link` returns REAL RSSI: `-36 dBm`** (verified on .54); `iw dev wlan0 station dump` also gives `signal`/`signal avg`. → change the wifi-tier source from /proc/net/wireless to `iw`. dBm→tier: >-55=3, -55..-70=2, <-70=1. **STILL TO BAKE** (the wifi-signal-tiers patcher / NetworkStateWatcher). [[ragnarok-ssh-icon-live-dynamic]]

## ✅ BAKED: smart WiFi on screen-off (Cole chose "keep WiFi only if downloading")
Baked into SOURCE `packages/rocknix/sources/scripts/ragnarok-fake-suspend` (ships to /usr/bin, survives flash): added `wifi_standby()` + `wifi_resume()`, wired into `do_suspend_actions`/`do_resume_actions`.
- On screen-off: samples wlan0 rx+tx bytes over 2s; if **> 100KB/2s** (active scrape/download/netplay) radio stays ON, else `rfkill block wifi` + flag file.
- On resume: `wifi_resume` unblocks only if the flag is set (won't fight a manual block).
- Opt-out: `set_setting system.screenoff.wifi keep` = always keep radio on.
- Syntax-checked (`bash -n` OK), owned builder:builder.
- ⏳ **NOT yet validated on a live screen-off cycle** — .70 needs a power-cycle (ssh down from the ip-link test). Validate: screen-off idle → wifi drops + current falls ~114mA → wake → wifi reassociates. Then it's DONE.

## Context on the existing screen-off (`ragnarok-fake-suspend`)
Cole disabled hardware suspend (`system.suspendmode=off`) because real s2idle broke WiFi/charge/OTG. His "pure screen-off" already does backlight-off + powersave governors + park cores + mute — but those only save ~40mA total; it left WiFi fully ON on purpose ("so downloads keep running"). That 114mA radio WAS the drain. The smart-wifi bake closes it. [[ragnarok-power-suspend-rework]] [[ragnarok-screensaver-charges-while-off]]

## Devices
- **.54 = MAIN** (hands-off risky tests). **.70 = disposable test** (Cole: "do whatever"). Verified device paths: GPU devfreq `/sys/class/devfreq/ff320000.gpu`, DDR `/sys/class/devfreq/dmc` (blob-pinned no-op), DRM connector DSI-1 (CRTC stays ACTIVE behind blank), one cpufreq `policy0`, SDIO wlan `mmc2:0001:*`. Tools present: iw, rfkill, bc, mako-notify. MISSING: wlopm, weston-dpms.
