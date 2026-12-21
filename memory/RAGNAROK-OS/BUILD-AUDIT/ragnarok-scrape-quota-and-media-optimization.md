---
name: ragnarok-scrape-quota-and-media-optimization
description: "Why the PC scrape hit ScreenScraper's daily limit and how it's fixed: SS bills per API request (info + EACH media asset), ~6 req/game; disabled unused marquee+texture downloads → ~4 req/game (33% less); auto-resume watcher set up. State of what's scraped."
metadata: 
  node_type: memory
  type: project
  originSessionId: 63f2f105-8866-4765-a92f-e8b0b77ceb67
  modified: 2026-08-04T11:19:09.454Z
---

# 📉 SCREENSCRAPER QUOTA MECHANICS + MEDIA OPTIMIZATION (8/4)

**ScreenScraper counts API REQUESTS, not games** — and each media asset is a separate request.
Per game Skyscraper was firing ~6 requests: 1 game-info lookup + downloads for screenshot, cover(box),
wheel, **marquee**, **texture**. Cole's "see-through mix" (`artwork.xml`) only uses **screenshot + cover +
wheel** (marquee output is GENERATED from the wheel — no download needed; texture unused). So marquee +
texture = ~2 wasted requests/game = ~1/3 of every request thrown away.

**16,325 games scraped × ~6 req ≈ 100,000 → exhausted his full daily quota 8/4.** Cole's account
`[REMOVED]` (6 threads, contributor) genuinely has ~100k/day; it got spent legitimately (multi-media
math + skipped-game lookups + US-box region fallbacks + early ANONYMOUS 1-thread runs before creds applied).
Cole nailed the cause himself: "they count every little item as a scrape." He was RIGHT — never tell him the
account is wrong or 100k didn't happen.

## The fix (applied, VERIFIED in source)
`~/.skyscraper/config.ini` `[main]`: added `cacheMarquees="false"` and `cacheTextures="false"`
(backup `config.ini.bak-preopt`). Verified real, not a no-op: `abstractscraper.cpp` gates the fetch —
`case MARQUEE: if(config->cacheMarquees){ getMarquee(game); }` — so false means the `downloadImageWithRetry`
network call never fires. Result: ~6→~4 req/game (**33% fewer**), same mix look. 100k/day now ≈ 25,000
games/day instead of ~16,600. Settings live at `settings.cpp` / `scraperworker.cpp` / `abstractscraper.cpp`.

## Auto-resume = WINDOWS SCHEDULED TASK (survives session restart AND reboot)
⚠️ In-session background watchers DIE on Claude Code session teardown (`run_in_background` shells are reaped;
`nohup &` gets orphan-killed). Do NOT rely on them for the multi-hour wait. The durable fix (8/4):
- Windows Scheduled Task **`RagnarokScrape`** → runs `C:\Users\Benta\.claude\run_scrape.cmd`
  (which does `wsl.exe -e bash -lc "bash ~/scrape_cron.sh"`) **every 20 min**, as the logged-in user.
- `~/scrape_cron.sh` — `flock -n` single-instance lock (`~/scrape.lock`) so fires never double-run/double-drain;
  then `bash ~/scrape_all.sh` (resumes from `~/scrape-state/done.txt`, two-pass gather+build, self-pauses on
  quota). Logs to `~/scrape-state/cron.log`.
- While quota capped each fire exits in seconds; when quota resets (~6pm ET / Paris midnight) the next fire
  scrapes for hours (lock held, other fires skip). Verified firing 8/4 07:17.
- Re-running is CHEAP: Skyscraper serves already-scraped games from cache (`~/.skyscraper/cache/<plat>/`),
  no re-requests. 25 done systems cost 0 to rebuild. `~/scrape_watcher.sh` is the OLD defunct approach.
- Delete the task when the library's fully scraped: `schtasks /delete /tn RagnarokScrape /f`.

## Scrape state 8/4 (25 systems DONE + cached)
Done: N64, SNES, Genesis, NES, GBA, GB, GBC, GameGear, MasterSystem, 32X, SegaCD(sega cd), Saturn, PSX,
Dreamcast, PSP, SNK-NEO GEO, Neo Geo CD, NDS, TG16, TG-CD, 3DO, NGPC, Atari 2600/7800/5200.
**Remaining** (watcher will finish on reset): Japan(tiny), rest of Atari 800, Atari Jaguar, Atari Lynx,
SNES Hacks, fbneo, Sega Sega CD, arcade.

⚠️ Quota is per-ACCOUNT: don't run this PC scrape + the other instance + the handheld on `[REMOVED]`
simultaneously — they share the same 100k and drain it in parallel. One scraper at a time.
Links: [[ragnarok-0803-screenscraper-WORKING-6threads]] [[ragnarok-0803-deploy-scrape-to-card]]
