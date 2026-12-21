---
name: ragnarok-curl-cacert-rocknix-mismatch
description: "ALL https on the handheld was broken (Archive Downloader, scrapers, updaters) — curl compiled for /run/rocknix/cacert.pem but the rebrand moved the bundle to /run/ragnarok/cacert.pem. Fix = symlink."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-29T05:05:59.182Z
---

🟢 **ROOT CAUSE (found 2026-07-29) — every curl HTTPS call on the device failed** with `curl: (77) error setting certificate file: /run/rocknix/cacert.pem` → http=000. This silently broke the **Archive Downloader**, scrapers, and online updaters (it looked like "no WiFi" but DNS/network were fine).

**Why:** curl was **compiled** with the old ROCKNIX default CA path `--with-ca-bundle=/run/rocknix/cacert.pem`. The OS rebrand ROCKNIX→Ragnarök moved the runtime bundle to **`/run/ragnarok/cacert.pem`** (built at boot by `/usr/bin/openssl-config`, via `openssl-config.service`; the `/etc/ssl/cert.pem` + `/etc/pki/tls/certs/ca-bundle.crt` symlinks also point at `/run/ragnarok/`). Nobody creates `/run/rocknix/cacert.pem` anymore → curl's default path is a dangling file. `/run` is tmpfs so it must be regenerated every boot.

**THE FIX = point the old path at the real bundle:** `mkdir -p /run/rocknix; ln -sf /run/ragnarok/cacert.pem /run/rocknix/cacert.pem`.
- **Baked into source:** `packages/security/openssl/scripts/openssl-config` — added the mkdir+symlink after it builds `/run/ragnarok/cacert.pem` (runs early at boot via openssl-config.service). Every future flash is fixed.
- **Live-persisted on his current SD:** `/storage/.config/system.d/ragnarok-cacert-compat.service` (oneshot, After=openssl-config.service, `ln -sf /run/ragnarok/cacert.pem /run/rocknix/cacert.pem`), enabled via the `multi-user.target.wants` symlink in that dir. Survives reboots.
- Verified: default `curl https://archive.org` → **200**; the Archive Downloader's advancedsearch API returned **648** game-boy results and metadata listed real ROM zips. **The downloader now works.**

⚠️ If online stuff ever "can't reach the internet" but DNS resolves, suspect this cert path first — `curl -v https://... 2>&1 | grep -i cacert`. The real bundle is `/run/ragnarok/cacert.pem` (~228KB). Deeper fix would be rebuilding curl with `/run/ragnarok`, but the symlink avoids that.

[[retroarch-online-updater-fix]] [[ragnarok-ai-server-and-updater]] [[ragnarok-debrand-scope]] [[ragnarok-romfolder-button]]
