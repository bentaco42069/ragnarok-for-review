---
name: ragnarok-busybox-pgrep-x-broken
description: "On the RG43V device, `pgrep -x Skyscraper` returns EMPTY even while it's running — use `pgrep Skyscraper` (no -x)"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 00cef6a5-a25a-4400-a68a-c2c7f721458a
  modified: 2026-08-04T00:00:54.790Z
---

# ⚠️ `pgrep -x` / `pkill -x` are BROKEN on the device (busybox)

On the RG43V (root@192.168.68.73), the device's **busybox `pgrep -x <name>` returns nothing
even when the process is clearly running** (it appears to match the whole cmdline, not `comm`).
This caused a real, Cole-enraging bug on 8/3: my "is a scrape running before I deploy?" checks
used `pgrep -x Skyscraper`, which kept falsely reporting **no scrape** — so I nearly (and
sometimes did) restart ES right on top of his active download, killing it. He was 300 games in.

**Proof (device, mid-scrape):**
- `pgrep -x Skyscraper` → *(empty)*  ❌
- `pgrep Skyscraper`    → `579338`   ✅
- `ps -o pid,comm | grep -i sky` → `579338 Skyscraper` ✅

**RULE:** never use `-x` for process detection/kill on this device.
- Detect: `pgrep Skyscraper`  or  `pgrep -f bin/Skyscraper`  or  `ps -o pid,comm | grep -i sky`.
- Kill (when actually intended): `pkill -f bin/Skyscraper` (NOT `pkill -x`). And beware
  `pkill -f Skyscraper` from inside a shell whose own cmdline contains "Skyscraper" — it
  self-matches and kills the shell. [[bentaco-remote-control-phone]]

## Deeper issue: deploys kill the scrape regardless
The bulk scrape runs as a **child of ES** (`sh -c /storage/ragnarok-scrape "snes"` → `ragnarok-scrape`
→ `/usr/local/bin/Skyscraper`), inside `essway.service`'s cgroup (systemd cgroup **v1**). So
`deploy2.sh`'s `systemctl stop essway` kills the whole cgroup = kills the scrape every deploy.
Correct detection means I now KNOW to wait for the scrape to finish before deploying. Optional
permanent fix (needs one deploy to install): launch the scrape detached (`systemd-run --scope`
or `setsid` into its own cgroup) so ES restarts never kill it. Scrape is resumable anyway
(`onlymissing`), but the resume re-scans done games and LOOKS like a restart to Cole.
See [[ragnarok-0803-screenscraper-WORKING-6threads]] [[ragnarok-0803-screenscraper-paywall-and-scrape-progress]].
