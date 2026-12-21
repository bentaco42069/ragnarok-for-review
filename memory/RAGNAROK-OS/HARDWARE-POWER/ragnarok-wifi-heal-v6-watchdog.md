---
name: ragnarok-wifi-heal-v6-watchdog
description: "WiFi-on-boot fix v6 (8/3) — data-driven from wifi-heal.log. Fixes the \"wlan0 up but no IP → 5 useless gentles → GAVE UP\" failure by escalating to a driver reload, AND makes recovery PERSISTENT via a 45s systemd watchdog timer so it can never permanently give up. Live on /storage AND now BAKED INTO SOURCE (8/4). Cole confirmed WiFi survived 3-4 cold reboots = POSSIBLY WORKING (not yet clean-flash-proven)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T06:27:24.344Z
---

# 📶 WiFi-on-boot v6 — escalate + persistent watchdog (2026-08-03) — 🟢 POSSIBLY WORKING + BAKED 8/4

Cole demanded the boot-WiFi be NAILED after a reset left WiFi dead. Read the history first
([[ragnarok-wifi-connect-heal]], [[ragnarok-0803-brick-recovery-state]]) — do NOT go in blind.

## 🟢 8/4 — Cole's live verdict (POSSIBLY WORKING, his exact framing)
> *"It's restarted completely the system 3 maybe 4 times now and the WiFi is still there since you
> did all that shit so I guess keep it."*
WiFi held across **3-4 full cold reboots** = the watchdog/escalation are actually catching it. Cole
said KEEP IT + bake it everywhere. NOT yet clean-flash-proven (the bake below is untested by a rebuild),
so log it as **possibly working**, not settled. Never downgrade this to "broken" without new evidence.

## The real failure (from `/storage/wifi-heal.log`, not a guess)
The v5 heal is a **oneshot**. Log showed a bad boot where **wlan0 existed but never got an IP**;
v5 only did `gentle` (connman enable/scan/restart) **5×, all failed, then "FAILED after 5 tries" =
GAVE UP.** ~20 min later a re-run recovered it. Two holes: (1) gentle alone can't fix iface-up-no-IP;
(2) oneshot never retries → WiFi stays dead till manual reboot. (The other failure mode, **no wlan
iface = SDIO probe race**, was already handled by the driver reload + `ff890000.mmc` unbind/bind.)

## v6 fix (DEPLOYED live, VERIFIED)
`/storage/.config/ragnarok-wifi-connect-heal.sh` **v6** (v5 saved as `.v5-backup`):
- **ESCALATE:** iface-present-but-no-IP now does `gentle` **twice**, then falls through to
  `reload_driver` (rk915 modprobe -r/power-cycle/SDIO re-probe/modprobe = forces re-association).
  Tries raised 5→8.
- **`watch` mode:** skips the boot grace loop; `has_ip && exit 0` instantly (ZERO churn when up).
- **PERSISTENT watchdog:** new units in `/storage/.config/system.d/`:
  `ragnarok-wifi-watch.service` (oneshot → `...connect-heal.sh watch`) +
  `ragnarok-wifi-watch.timer` (`OnBootSec=90 OnUnitActiveSec=45`), enabled via symlink in
  `/storage/.config/system.d/timers.target.wants/`. Fires every ~45s forever → any bad boot / drop /
  post-reset stall auto-recovers within ~45s. **Verified:** fired 22:18:49 then 22:19:38, watch=exit0,
  SSH stayed online. systemd loads these from `/storage/.config/system.d/` (FragmentPath confirms).
- ⚠️ Recovery PATH not live-testable remotely (breaking WiFi cuts SSH). Logic is data-driven + safe path proven.

## ✅ BAKED INTO SOURCE 8/4 (survives a clean flash) — divergence RESOLVED on source side
Pulled the 3 PROVEN live files off .73 and baked them into `packages/rocknix/`:
- **v6 logic** → `sources/scripts/ragnarok-wifi-selfheal` (overwrote the old gentler v5; installs to
  `/usr/bin/ragnarok-wifi-selfheal`; handles `--boot` grace / `watch` / `force`). Syntax-checked, LF, 0755.
- **`system.d/ragnarok-wifi-selfheal.service`** — boot run, now **backgrounded** (`sh -c "... & exit 0"`,
  TimeoutStartSec=30) = the live 8/1 nofreeze drop-in folded in so a multi-attempt heal can't stall boot.
  Still `enable_service`d at package.mk line 119, `WantedBy=ragnarok.target`.
- **`system.d/ragnarok-wifi-watch.service`** (`ExecStart=/usr/bin/ragnarok-wifi-selfheal watch`) +
  **`ragnarok-wifi-watch.timer`** (`OnBootSec=90 OnUnitActiveSec=45`, `WantedBy=timers.target`) — NEW.
- **package.mk line 120** (inside the `DEVICE=RK356X` guard): `enable_service ragnarok-wifi-watch.timer`.
  Verified `enable_service` (config/functions:1654) reads WantedBy → makes the `timers.target.wants`
  symlink, so the watchdog auto-enables on a clean flash exactly like it's symlinked live now.
- system.d/* auto-install to the image (precedent: selfheal.service already lands in the built image).
- ⚠️ Do NOT re-run the Jul-14 `patch-power-robustness.sh` (regresses to broken v1 selfheal).
- ⚠️ Minor, non-urgent: the LIVE device still runs the `/storage/.config/...connect-heal` naming (that's
  what survived the 3-4 reboots). /storage persists across a re-image, so post-flash BOTH could run —
  harmless (heal is idempotent, exits fast when up). Don't touch the working live device to "reconcile."
- Archive: `F:\Files\Ragnarok-WIFI-v6-BAKED-20260804\`. Scratchpad: `.../scratchpad/wifi-bake/`.

## 🟢 8/4 later — DNS + POWER-SAVE now folded into the SAME baked self-heal (md5 8f3ec84b)
Diagnosing "slow + shitty internet" 8/4 found the REAL cause was NOT radio speed (radio hits its
MCS7 ceiling): the wlan0→wlan1 **rename** (from the heal's driver reload) stranded TWO things →
connman went idle → **DNS died** (resolv.conf empty, nothing resolved) AND the wifi-turbo power-save
killer (targeted wlan0) never ran → **power-save ON throttled download ~2.9→ it doubled to ~6 with it off.**
Fix = added `enforce()` to `packages/rocknix/sources/scripts/ragnarok-wifi-selfheal`: on the CURRENT
iface (any name) it sets `power_save off` + writes nameservers (router + 1.1.1.1 + 8.8.8.8) to
`/run/connman/resolv.conf` if empty. Called every 45s in watch mode + on boot-connect. So the rename
can never again strand DNS or power-save. BAKED (self-heal md5 8f3ec84b, F: refreshed). LIVE device also
has a standalone `/storage/.config/autostart/ragnarok-wifi-dns-turbo.sh` doing the same (minor divergence;
both work). ⚠️ Raw speed still ~6 (single) — capped by missing RF cal (don't exist) + router on ch5
(worst 2.4GHz channel); the big lever is Cole moving the router to ch 1/6/11. See [[ragnarok-wifi-connect-heal]].
