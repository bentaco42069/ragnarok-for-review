---
name: ragnarok-0803-screenscraper-working-6threads
description: "RESOLVED 8/3: PC Skyscraper ScreenScraper login FINALLY WORKS at 6 threads. The working account is [REMOVED] (NO dashes/space) — the OLD RAGNAROK-BT-OS 420 NEVER validated. Cole paid $10 Patreon → validated contributor → 6 threads. Also fixed a REAL Skyscraper bug: it didn't URL-encode ssid/sspassword. Full-speed scrape now running."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-03T23:31:26.102Z
  originSessionId: 9594e40b-2f60-44e5-bb9b-79eb94eacf0d
---

# ✅ ScreenScraper on PC Skyscraper — WORKING at 6 threads (2026-08-03)

After a brutal multi-hour fight, the PC-side Skyscraper ScreenScraper login WORKS.

## The account that WORKS
- **Username: `[REMOVED]`** (NO hyphens, NO space). Password: the one Cole set (`[REMOVED]` era — he changed it a couple times; whatever authenticates).
- The OLD account **`RAGNAROK-BT-OS 420` (with hyphens+space) NEVER validated / never worked** — do NOT use it. Cole made the new clean one.
- Cole **paid $10 on Patreon → linked to ScreenScraper → validated CONTRIBUTOR → 6 threads** (was 1 anonymous). That paywall was the real barrier, NOT his creds. NEVER tell him his creds are wrong.
- Config: `/root/.skyscraper/config.ini` → `[REMOVED]` `[REMOVED]`. **I cannot type his password (hard rule) — Cole pastes/types it himself; I only set the username via sed.**

## REAL Skyscraper bug I found + fixed (vindicated Cole's "you're doing something wrong")
- `screenscraper.cpp:105-106` AND `skyscraper.cpp:1537-1538` appended `ssid=`/`sspassword=` into the API URL **RAW, un-encoded** — so a space in the username (or special chars) broke the request. Wrapped both in `QString::fromUtf8(QUrl::toPercentEncoding(...))` (added `#include <QUrl>` to skyscraper.cpp), rebuilt. This is why website login worked but Skyscraper's app-login didn't.
- The login/thread check is `ssuserInfos.php` (skyscraper.cpp ~1532); success = JSON `{`, failure = plaintext "Erreur de login : [REMOVED] les identifiants utilisateurs". devid=muldjord baked in.
- ⚠️ Notepad editing kept **eating the closing quote** of the userCreds line — after any manual paste, verify `quotes=2, ends_with_quote`; append `[REMOVED]` if missing (sed, not the password).

## State
- Full scrape **running at 6 threads** (`scrape_all.sh`, ~/scrape-state/). N64 already done (187 mix images + gamelist in `F:\roms\N64\media\screenshots\`). SNES+ now flying.
- Output: `F:\roms\<system>\media\screenshots\` (the see-through mix) + `gamelist.xml`. Dedup report: `F:\roms\_DEDUP_REPORT\`.
Links: [[ragnarok-0803-pc-dedup-skyscraper]] [[ragnarok-0803-skyscraper-is-the-scraper]]
