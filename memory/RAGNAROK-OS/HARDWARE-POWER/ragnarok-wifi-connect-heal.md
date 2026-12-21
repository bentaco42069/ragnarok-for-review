---
name: ragnarok-wifi-connect-heal
description: "WiFi flapping / 4-reboots ROOT CAUSE (8/2): heal scripts hardcoded wlan0, but RK915 re-registers as wlanN (N CLIMBS every reload → wlan10) → heal never finds wlan0, reloads forever = the flap. FIX: interface-agnostic gentle heal (live /storage + baked selfheal source). Boost was a separate, already-fixed issue."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-08-02T08:45:54.657Z
---

# 📶 WiFi flapping + 4-reboots — REAL root cause found & fixed (2026-08-02)

**🔑 THE ROOT CAUSE (8/2, proven live):** every rk915 driver reload re-registers the netdev as the **next** number — `wlan0 → wlan1 → … → wlan10` — because the old netdev name isn't freed first. **Both** heal scripts hardcoded `wlan0`. So after even one reload, `wlan0` no longer exists → the heal concludes "disconnected" → power-cycles/reloads → interface climbs again → **infinite churn = the WiFi flapping Cole saw**, and the old selfheal's "reload up to 10×" loop is literally what produced `wlan10`. Confirmed live: device was fully connected the whole time on **wlan10** (SSID The Collective, IP .73) while the heal insisted it was down.

**THE FIX (8/2):**
- **Live on .73 (persists in /storage):** rewrote `/storage/.config/ragnarok-wifi-connect-heal.sh` → **v3, interface-agnostic + gentle**. `wif()` finds whatever `wlan*` has a `/wireless` dir; `has_ip` checks THAT iface. Only reloads the driver when **no** wireless iface exists at all (true probe race); otherwise just `connmanctl enable/scan` + `systemctl restart connman`. Verified: on the live wlan10 it exits "connected on its own (wlan10)" with **fw-loads 24→24 (ZERO reloads)** = no more churn.
- **Baked to source:** `projects/ROCKNIX/packages/rocknix/sources/scripts/ragnarok-wifi-selfheal` rewritten same way (`--boot`/`--repair` kept, since the Jomsborg **"Fix WiFi" button** calls it — the button used to CAUSE the wlan10 storm). No functional `wlan0` refs left (2 remaining are in comments).
- `wlan10` resets to `wlan0` on next clean reboot; no need to reboot now (WiFi is up & stable).
- ⚠️ The old selfheal (`WantedBy=ragnarok.target`) is **disabled** on device; connect-heal (`WantedBy=multi-user.target`, After=connman) is the enabled one. Don't re-enable both.

**LESSON:** never hardcode `wlan0` on this chip. A reload-loop that checks a fixed iface name is a self-inflicted flap generator. Gentle-first (bounce connman) beats reload; reload only when the iface is truly gone.

---
## (older 7/30 notes — superseded by the 8/2 root cause above)
# 📶 WiFi doesn't connect on boot → auto-heal (2026-07-30)

**Symptom (Cole):** on power-on the WiFi sometimes doesn't come up / connect the first time; he had to **restart the whole machine** to get WiFi. (NOT the "boost/6GHz" thing — that was already fixed, see [[bentaco-internet-dock-usb2]].)

**Hardware:** WiFi = **RK915** (Rockchip SDIO WiFi, module `rk915`, on mmc2 @ 400kHz SDIO). Managed by **connman** with **iwd** backend (both active). MAC 3e:b3:04:b4:1a:27. dmesg logs two MISSING RF files (non-fatal, driver uses defaults): `rk915_cal.bin`, `rk915_rf_para.txt`.

**Root cause:** RK915 SDIO **probe race** on cold boot — chip may not enumerate in time, OR wlan0 comes up but connman never associates.

**What already existed:** `/usr/bin/ragnarok-wifi-selfheal` + `ragnarok-wifi-selfheal.service` (WantedBy=ragnarok.target) — reloads rk915 up to 10× until **wlan0 exists**. GAP: it only checks wlan0 EXISTS, not that WiFi actually CONNECTED (got an IP). So the "wlan0 up but no association" case was never healed → manual restart.

**FIX (added, persistent in /storage):**
- Script `/storage/.config/ragnarok-wifi-connect-heal.sh` — waits ~24s for a real connection (`ip -4 addr show wlan0` has `inet`); if none, loops (≤5×): if no wlan0 → reload rk915; if wlan0 but no IP → `connmanctl enable/scan wifi` + `systemctl restart connman`; exits as soon as connected. **NO-OP when already connected** (verified: exits "connected on its own"), so safe on good boots.
- Unit `/storage/.config/system.d/ragnarok-wifi-connect-heal.service` (Type=oneshot, After=connman, WantedBy=multi-user.target), `systemctl enable`d → symlink in `/storage/.config/system.d/multi-user.target.wants/` (persistent). Local copies: `scratchpad/ragnarok-wifi-connect-heal.sh` + `deploy-wifiheal.sh`.

**Couldn't test the recovery path live** (breaking WiFi cuts my SSH; failure is intermittent). It automates exactly Cole's manual restart-recovery. If it still misses on a real bad boot: strengthen it (more retries, longer waits, or a deeper rk915/DTB SDIO-power fix — riskier, needs rebuild). ⚠️ Bake into image source for a clean build ([[ragnarok-es-clean-build-debt]]).

Device: hostname **Ragnarok**, DHCP IP HOPS — find with `scratchpad/find-device.sh` (scans 192.168.68.0/24). Links: [[ragnarok-device-ssh]] [[ragnarok-fullshutdown-charger-restart-FIXED]].
