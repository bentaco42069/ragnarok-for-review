---
name: ragnarok-static-ip-per-device
description: "⛔ Cole (8/9, repeated): his handheld IP must be STATIC — when DHCP hands it a fresh IP, that IP LOCKS and never changes again (his .54 kept drifting to .101 etc). CRITICAL nuance he SPELLED OUT so it isn't botched: it's PER-DEVICE — each handheld locks ITS OWN assigned IP. Do NOT hardcode ONE shared IP into all handhelds (would cause IP conflicts; he explicitly said 'I don't want my IP on every handheld'). Universal MECHANISM, per-device RESULT. Stack = connman. Must be BAKED to source (survives flash), not a live edit. WAS MISSED in the 8/9 audit."
metadata:
  node_type: memory
  type: project
  originSessionId: cee694c3-58cf-4093-8854-5de409bed7e1
  modified: 2026-08-09T10:01:05.694Z
---

# ⛔ STATIC IP — per-device lock, universal mechanism (Cole 8/9)

**His words:** *"I want my IP static — then when they pop up a fresh IP, it STAYS and doesn't constantly change. I don't want my IP on every handheld (I feel like I have to say that or you're gonna fuck it up)."*

**The requirement, exact:**
- The IP the device currently has (whatever DHCP gave it) must become **STATIC / locked** so it never changes again → SSH always hits the same address.
- **PER-DEVICE:** each handheld locks **its own** assigned IP. **NEVER hardcode one shared IP across all devices** (that causes address conflicts — and he explicitly forbade it).
- **UNIVERSAL mechanism** (the fix works on every handheld: RG43V/RG43H/Mini), **per-device outcome.**
- **BAKED to source** (a wired service/patcher) so it survives a clean flash — NOT a live-only `/storage` edit (that reverts, the exact problem).

**Correct approach (his stack = connman, NOT networkd/NetworkManager):**
- A baked one-shot/`connman` mechanism that reads the device's CURRENT lease (IP + gateway + netmask + DNS) and rewrites the connman service config from DHCP → **manual/static with those exact values**, so the current IP is pinned. Runs per-device, keeps each device's own IP. (connman service settings live in `/var/lib/connman/<service>/settings`; set `IPv4.method=manual` + `IPv4.address/netmask/gateway`, `Nameservers`.)
- Verify live on device, then bake as a `ragnarok-*` service in `packages/rocknix/system.d/` + script in `sources/scripts/`.

**Status 8/9:** device reachable at 192.168.68.101 (was .54 — proof it drifts). SSH root@<ip> pw ragnarok, sway runtime `/var/run/0-runtime-dir`. NOT yet built — do it universal + baked. [[ragnarok-everything-universal]] [[ragnarok-device-ssh]]

**LIVE VALUES pulled 8/9 (the numbers to pin for THIS device — each other device pins its own):**
IP=`192.168.68.101`, netmask=`/22` (255.255.252.0), gateway=`192.168.68.1`, iface=`wlan0`, DNS via systemd-resolved stub `127.0.0.53`.
**✅ WRINKLE RESOLVED 8/9: connman IS the manager.** Its storage is **`/storage/.cache/connman/`** (persistent, on /storage) — NOT `/var/lib/connman/` (that's empty, a red herring). The wifi service settings file = `/storage/.cache/connman/<service_id>/settings`. (The "no daemons running" check was a FALSE negative — BusyBox `pgrep -x` is broken [[ragnarok-busybox-pgrep-x-broken]]; connmand runs fine.)
**THE FIX (ready to build):** per-device auto-pin service that reads the device's current lease (IP/netmask/gw/DNS) and rewrites `/storage/.cache/connman/<service>/settings` → `IPv4.method=manual` + `IPv4.netmask_prefixlen`/`IPv4.local_address`/`IPv4.gateway`, then `connmanctl config <service> --ipv4 manual <ip> <netmask> <gw>`. Universal (every handheld self-pins its OWN IP), BAKED as a `ragnarok-*` service in source so it survives a flash. Do live-test on .101 first (verify wifi stays up), THEN bake. ⛔ don't hardcode one IP across devices.
