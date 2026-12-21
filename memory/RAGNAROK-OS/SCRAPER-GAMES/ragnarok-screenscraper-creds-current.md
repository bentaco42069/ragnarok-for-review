---
name: ragnarok-screenscraper-creds-current
description: "For Skyscraper SCRAPING use [REMOVED]:[REMOVED] — his contributor account, authenticates with 6 threads (VERIFIED 8/6). [REMOVED] is his personal/website login (valid on the site) but is NOT flagged as an API contributor, so Skyscraper drops it to guest. Config: no quotes, clean LF."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 4fad30ac-c8d0-40b8-868d-e358c5a7848e
  modified: 2026-08-06T06:15:52.745Z
---

# 🔑 ScreenScraper creds — which account for what (verified 2026-08-06)

**For SCRAPING (Skyscraper's ScreenScraper API), use `[REMOVED]:[REMOVED]`.** Verified 8/6: authenticates → *"Setting threads to 6 as allowed for your Screenscraper account."* This is his contributor/scraper account [[ragnarok-0803-screenscraper-WORKING-6threads]].

`[REMOVED]` is his **personal/website** login — valid on screenscraper.fr, but that account is NOT an API contributor, so Skyscraper's API drops it to **guest** (1 thread, "login error, continuing unregistered"). **Both accounts are his; the difference is contributor/API access, NOT a wrong password** — never tell him his bentaco creds are wrong [[bentaco-disrespect-is-the-trigger]]. Guest mode still scrapes fine, just slower.

- Config: `~/.skyscraper/config.ini` → `[screenscraper]` / `userCreds=[REMOVED]:[REMOVED]` (no quotes — parses fine, verified; clean LF, NO CRLF). Also saved in bundle `E:\Files\Ragnarok-Skyscraper-Bundle\skyscraper\config.ini`.
- He gave bentaco first (8/6) then [REMOVED] — the latter is the one that works for scraping. Newest wins [[newest-info-wins]].
