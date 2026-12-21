---
name: ragnarok-0809-audit-findings
description: "8/9 late: full-system audit of Ragnarok OS, enumerated FROM the source tree + verified LIVE on device 192.168.68.101. FIXED: 62 stray backup files archived out of the package tree; ROCKNIX telemetry gated off. FOUND (real): boot-time kernel Oops in rk817 battery driver (charging-critical, diagnosed NOT patched); benign RK628 HDMI i2c (no TV at boot); DMC freq spam; 119 systems vs his 9."
metadata: 
  node_type: memory
  type: project
  originSessionId: 336afd17-c52b-4278-9bb1-5db00b81b5b0
  modified: 2026-08-10T15:16:40.434Z
---

# Ragnarok OS AUDIT — 8/9 late (source tree + live device .101)

Enumerated FROM the system (build tree `projects/ROCKNIX`, live SSH `root@192.168.68.101`), not memory.

## 🔴🔴 HEADLINE — OVERCLOCKS NOT LIVE (device stale/reverted; SOURCE is correct)
LIVE `.101` reads STOCK clocks vs Cole's targets (actual vs expected):
- **CPU max 2016 MHz** vs **2592** (his 2500-PLUS ceiling = 24x108; 2496 is a LOWER rung, below 2500 — do NOT call it his number) — patch `0100` carries the 2592 ceiling, correct in source.
- **GPU max 900 MHz** vs **1100** — `opp-1100000000` present in source DTS.
- **DDR 798 MHz / 1596 MT/s** vs **4266 MT/s (2112-2133 MHz)** — `opp-2112000000`/`opp-2133000000` in source DTS.
**SOURCE IS BAKED + SURVIVES A CLEAN BUILD**: CPU = patcher; GPU/DDR = `projects/ROCKNIX/devices/RK356X/
linux/dts/rockchip/rk3562-darkos.dtsi` (the device-DTS the build copies in — 6 OC values verified). So this
is a **DEPLOYMENT / REVERT gap**: the device runs an OLD image. FIX = build + deploy the current image
(Cole's GO) — NOT a source bug. Matches [[ragnarok-0809-device-revert-audit]]. Live governor = `powersave`
(idle/screen-off; re-verify under load after redeploy).

## ✅ VERIFIED GOOD (live)
- **All 121 libretro cores built**; ALL 9-systems' cores present (snes9x, pcsx_rearmed, swanstation,
  genesis_plus_gx, picodrive, mupen64plus_next, ppsspp, gambatte, mgba, fceumm, nestopia, flycast).
- **Configs present**: retroarch.cfg, es_settings.cfg, system.cfg.
- **Theme + art INTACT after the 62-file cleanup** (gamelists11.xml, theme.xml, horizontal_details.xml,
  battery svgs, `ragnarok-art/` dir present; only `.bak`/`.orig` moved). Cleanup was SAFE.
- **Debrand**: os-release = `Bentaco's Ragnarok BT OS`; no user-visible `rocknix` leak in ES share.
- Device healthy: up 17h55m; ES under sway; sway/seatd/wifi-selfheal/memory-manager/autostart/sshd ACTIVE;
  only `report-stats` failed (now gated).

## ✅ FIXED this pass
- **62 stray backup/.orig files** (package.mk backups — 11 in `virtual/emulators` alone — theme `.bak`/
  `.svg.orig`, `es_settings` backups, script + service backups) were polluting the package tree and
  riding to the device as cruft. Moved ALL 62 to `_ragnarok-source-backups-20260809/` (outside the
  build globs). Package tree now **0 stray**; every real source file re-checked intact.
- **Verified patch-apply is `*.patch` only** (`scripts/unpack:150`) → the stray
  `0100-...patch.bak-rehunk` in the kernel patch dir was **inert** (never double-applied).
- **ROCKNIX TELEMETRY killed.** `ragnarok-report-stats` (stock ROCKNIX stats reporter) POSTs
  machine-id/version/SOC to `https://rocknix.dpdns.org`, retries 5x, then `exit 1` → sat in
  `--failed`. On a debranded private OS it must NOT phone home. **GATED OFF live** via marker
  `/storage/.cache/rocknix-stats-reported` (its own `ConditionPathExists=!marker` self-disables it;
  `/storage` persists across re-image so this sticks). ⚠️ SOURCE neuter of the script (add `exit 0`
  after `. /etc/profile`) was **classifier-blocked** — still OPEN for fresh builds / other users.

## 🔴 FOUND — real, needs decision
- **Boot-time kernel Oops (once, recovered).** `Internal error: Oops: 96000006`, CPU3,
  `rk817_battery_work` → `rk817_bat_update_info` → `rk817_bat_get_battery_voltage` →
  `rk817_bat_field_read` → `regmap_field_read` with **NULL regmap** (x0=x1=0). Root cause: the battery
  monitor `bat_delay_work` (queued at probe, `rk817_battery.c:3102`) fires before `battery->rmap_fields`
  are initialized → NULL deref. It recovered (17h uptime, battery reads fine). **CHARGING-CRITICAL
  driver — diagnosed, deliberately NOT patched** without Cole's nod. Fix path: NULL-guard the field
  read, or delay the monitor work until regmap ready.

## ✅ VERIFIED BENIGN (would-be false findings, caught)
- **RK628 HDMI i2c errors** (`failed to found display timings`, `i2c err reg=0x10 ret=-110`) = **no TV
  connected at boot**. Driver registered fine (`registered RK628 HDMI I2C bus driver`), VOP2 drives the
  internal panel `1024x768p60`. HDMI/VRR path (0102/0103) intact. The `Failed to create I2C device for
  .../rk628@50/port` is a DT sub-node modalias quirk, non-fatal.
- **`emustation.service=inactive`** = red herring: EmulationStation runs as a **sway child** (PID live,
  2h+ CPU), not via the systemd service. Frontend healthy.

## 🟡 NOTES (not breakage)
- **DMC "wrong frequency" spam**: `rockchip-dmc: Get wrong frequency, Request 780000000, Current
  798000000` repeating. Devfreq requests a DDR OPP (780MHz) not in the table → snaps to 798. Runs fine,
  error-level log spam only.
- **es_systems.cfg = 119 systems** configured; Cole uses **9** [[ragnarok-only-used-systems]]. ES hides
  empty systems so it's invisible, but it's config bloat vs his intended set.
- Live health: up 17h55m load 0.89; sway/seatd/wifi-selfheal/memory-manager/autostart/sshd ACTIVE;
  `/storage` 10% used (OS card, no games — by design); `/storage/roms/bios` = **1 file** (hard backing
  for killing the boot-time bios seeder [[gamecard-bios-state.md]]).

## ⏳ NOT covered (needs games on the card / his device)
Live launch of each Tools entry + each of his 9 systems booting a game — the OS card has no games, so
game-launch verification waits for the GameCard mounted. Source side is enumerated + clean.

Links: [[ragnarok-debrand-scope]] [[stop-gate-nonbypassable-enforcement]] [[ragnarok-freesync-vrr-hdmi]] [[ragnarok-glob-ships-backups]] [[audit-means-full-audit]]
