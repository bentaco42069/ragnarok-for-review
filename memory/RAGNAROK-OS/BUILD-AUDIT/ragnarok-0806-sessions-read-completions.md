---
name: ragnarok-0806-sessions-read-completions
description: "8/6 read all 6 on-disk desktop sessions per Cole. KEY CORRECTIONS to stale memory: (1) CARD ART IS DONE — ~4k games, every system on the D: card has see-through art, nothing left but a handful of ultra-obscure titles ScreenScraper has no entry for. (2) Skyscraper INSTALLED on this ROG (WSL, [REMOVED]/[REMOVED], 6 threads). Plus PC Viking desktop theme + Firefox bridge both DONE. Open: Claude-frost reboot/Go-Gold click, gradient-gold-font impossible, netplay-private."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T09:09:02.919Z
---

# 🗂️ 8/6 — READ ALL 6 ON-DISK SESSIONS (per Cole "read em all")
Cole was right that I was "missing stuff": I'd been running on distilled memory, not the actual transcripts. Read all 6 (`C:\Users\Benta\.claude\projects\C--Users-Benta--claude\*.jsonl`, digested via scratchpad `digest_sessions.py`). These are DESKTOP-app sessions on THIS ROG — the phone remote-control "cloud archives" ran on SUPERX in `--remote-control` mode and did NOT sync files here (prior instances confirmed the same; the real content lives in memory + E: bundles + these transcripts).

## ✅ CORRECTIONS to stale memory (would have caused re-doing finished work)
1. **CARD ART = COMPLETE.** ~4,000 games got see-through art this session; **every system on the D: GameCard has art.** atari800 3,135, fbneo 374, tg16 215, ngpc 37, cps1 29 / cps2 38 / cps3 6, atarilynx 57 / atarijaguar 49, segacd 25, snesh 14, psx +25. cps/fbneo came from the `arcade` MAME art (no scrape needed); tg16+ngpc were RE-scraped (PNGs weren't on any plugged drive though gamelists catalogued them — Cole was RIGHT they were made). Only a handful of ultra-obscure individual titles ScreenScraper has NO entry for remain (would need a generated box). ⛔ SUPERSEDES the "left to do" lists in [[ragnarok-card-art-transfer-state]] + [[ragnarok-card-art-fill-state]] — DONE.
2. **Skyscraper INSTALLED on this ROG** (WSL Ubuntu-24.04; built Gemba fork; `/usr/local/bin/Skyscraper` + artwork.xml). Auth = **[REMOVED] / [REMOVED]** (6 threads, registered). Cole's `bentaco / [REMOVED]` is his ScreenScraper WEBSITE login — the scraper API rejects it; it needs the contributor account. ⛔ SUPERSEDES [[ragnarok-newpc-drive-map]] "WSL+Skyscraper not installed here yet."

## Region + scene spec (confirmed)
Region: **US box default, country-of-origin box only when NO US release.** Scene baked into the PNG = gameplay screenshot (flush top, see-through L/R/bottom) + cased box bottom-left + logo bottom-right. Theme adds on top: scrolling description (left, above the box) + console name top-right. Transfer tool = `deploy_transfer.pl` (reads E:\roms master, writes ONLY to D: card, exact-name match, never overwrites/deletes, preserves play counts). Drive map: D:=GameCard, E:=4TB external (E:\roms master + E:\_cardscrape bridge + backups), C:=Windows, F:=OS card (often unplugged) [[ragnarok-newpc-drive-map]].

## PC Viking DESKTOP theme (ROG) — DONE [[bentaco-pc-wallpaper-and-claude-frost]] [[bentaco-pc-seethrough-windows]]
30-sec wallpaper shuffle (.exe, 63 pics from Pictures), Claude-frost (alpha 210), see-through windows, gold cursors, Valhalla font — all wrapped into the **Go Gold** master button; backed up C:/F:/E:/OneDrive/memory.
- ⚠️ OPEN: `ragnarok-claude-frost` + `ragnarok-wallpaper` keepers DIE at reboot (Defender kills unsigned autostart; the 2 survivors have Defender exclusions). FIX is baked into Go Gold — needs Cole's ONE click to arm the exclusion (elevation can't be done from the agent context).
- ⚠️ OPEN / IMPOSSIBLE: Cole wants **gradient-gold + black-outline on system FONTS.** Windows paints live text ONE flat color — cannot gradient/outline real letters (cursor works only because it's an image). Confirmed against Microsoft Learn. Left unresolved + Cole frustrated. Do NOT re-promise it on live text.

## Firefox bridge — DONE [[bentaco-firefox-bridge-DONE]]
Always-on extension, published PUBLIC on GitHub. **Pro mode: Cole hits the button HIMSELF** (settled — does NOT need auto-defaulting; newest-wins over the older "pin AI mode as default" note in [[bentaco-firefox-browser-pro]]). ⛔ Making him do 2FA / GitHub / profile setup ENRAGES him ("you're supposed to be AI"). Open task from that session: "make netplay fix all-private again."

## THE thing (reconfirmed VERBATIM in 3 sessions)
Cole feels disrespected "as a person" when I ignore what he says, run on OLD info instead of what he just told me, or talk over him with victory-lap summaries. Not a technical note — the main one. [[bentaco-disrespect-is-the-trigger]] Believe him first, newest wins, actually listen.
