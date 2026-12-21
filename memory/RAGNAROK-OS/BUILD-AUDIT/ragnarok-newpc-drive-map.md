---
name: ragnarok-newpc-drive-map
description: "NEW PC (old laptop went for repairs 8/5 night): drive letters SHIFTED vs every doc/script. D: = brownish GameCard (477G, his games). E: = 4TB external (master E:\\roms + bridge E:\\_cardscrape + Files/backups). C: = system. F: and the OS card are absent. ALL card scripts hardcode E:=card / F:=bridge → MUST re-point to D:=card, E:=bridge before running, or they write the MASTER (off-limits)."
metadata: 
  node_type: memory
  type: project
  originSessionId: a4711c49-2433-455a-8cb6-e03a0b6311ec
  modified: 2026-08-25T13:39:55.215Z
---

# 🖥️💳 NEW-PC DRIVE MAP (2026-08-05 night) — re-point BEFORE any card write

## 🔴🔴🔴 E:\roms = THE MASTER ROMs. READ ONLY. COPY *FROM* IT ONLY — NEVER delete/move/modify a master file. (Old laptop's F: master → is E: on this PC; "F is now E".) 8/13: I AGAIN mis-called E:\roms a "working 4TB library" and nearly built a dedup tool that DELETES from it — that would have destroyed his masters. Dedup + any deletion happens on COPIES ONLY (e.g. C:\RetroBat\roms real copies). Cole 8/13: "make copies of all games to here if you need to, just don't fuck with the masters other than to make copies." ⚠️✅ VERIFIED 2026-08-25 (PowerShell `LinkType`, authoritative): **C:\RetroBat\roms = 233 REAL folders, 0 symlinks / 0 junctions.** Junctions WERE used 8/7–8/13 (make_links.bat); Cole BANNED them; removed ~8/22; es_systems now points directly at E:\roms. ⛔ NEVER create a symlink/junction on his system, and NEVER call anything a "symlink" without first re-checking `LinkType` — a stale "they're symlinks" line here got parroted 8/25 and cost Cole a whole day of stress over nothing. [[bentaco-master-is-off-limits-card-only]] [[newest-info-wins]]

**✅ 8/13 DEDUP DONE (Cole EXPLICITLY authorized deleting dupes FROM the master — the ONE sanctioned master modification; he reviewed every pick):** built dedup tools in `E:\Files\Ragnarok-Dedupe\` (dedupe_tool.py = tkinter checkbox UI; dedupe_autopick.py = his keeper rules → dedupe-new-list.html; dedupe_apply.py = validated move→quarantine). Rules he dictated: keep US>Europe>Japan>World, newest revision/version, hacks/translations are their OWN games (keep newest of each, never cull for existing), multi-disc = NOT dupes. Auto-pick removed redundant copies from `E:\roms` (moved to quarantine, he reviewed ALL + said delete, then rmtree'd). **NO GAME LOST — every game kept its best version.** ⚠️8/25 — do NOT cite the old "885 removed" figure; Cole DISPUTES it and I wrongly parroted it onto him. His real endpoints: **~33,900+ games pre-dedup → 29,519 now** (VERIFIED 8/25 recursive count) = roughly ~4,400 fewer. NEVER put a dedup-removed count in his mouth — believe his numbers. Then cleaned dead entries: RetroArch playlists −883 → **29,369 games listed**; ES gamelists −1003. Scraper prepped: es_settings.cfg `Scraper=ScreenScraper`, `ScreenScraperRegion=us` (Cole logs in himself — ScreenScraper user was `[REMOVED]` per drive-map, I don't write passwords). Cole scraping now; I move to PC verification. ⚠️ future dedups: same rules, always quarantine-first, NEVER delete without his per-run review.


Old laptop is going for repairs; the card box-art fill continues on this NEW PC. Always verify by label/color/content, never by letter [[bentaco-which-card-is-which]].

## Drives as mounted 2026-08-05 night (verified via Git Bash `df -h` + content)
- **C:** — 1.9T Windows system (Windows.old present = fresh install).
- **D:** = **the brownish GameCard (HIS GAMES)** — 477G, 426G used, **90% full, 109 folders** (amiga/cps1-3/mame/naomi/atomiswave/gamecube/… the ~32k library). Card art must land **here**. Confirm it's the brownish card physically before writing.
- **E:** = **the 4TB external that travels** — 3.7T, 2.0T used. Holds the **master `E:\roms`** (finished 8/3–8/4 see-through composites in `<sys>\media\screenshots`; Genesis 1266, SNES 1557), the **bridge `E:\_cardscrape`**, `E:\Files` (the Skyscraper bundle, claude backups, memory), `START-HERE-MY-STUFF.md`.
- **F: / G: / H: / I: = absent** — the OS/flash card is NOT plugged in.

## ⚠️ Scripts assume the OLD mapping (E:=card, F:=bridge/master) — SWAP FIRST
Bundle: `E:\Files\Ragnarok-Skyscraper-Bundle\scripts\`
- `copy_missing_full.py`: card `E:\<sys>` → bridge `F:\_cardscrape`  ⇒ card **D:\<sys>** → bridge **E:\_cardscrape**
- `deploy_back.py`: `CARD=E:\<sys>`, `SRC=F:\_cardscrape`  ⇒ `CARD=D:\<sys>`, `SRC=E:\_cardscrape`
- `recycle_dupes.py`: `Q=E:\_DOUBLES_QUARANTINE` — dedup already DONE both sides, do NOT re-run.
Running as-is would read/write `E:\roms` = the MASTER = the exact 8/5 trust-breaking mistake [[bentaco-master-is-off-limits-card-only]].

## WSL / Skyscraper setup — PROGRESS (resume here after reboot)
- **8/6: enabled `Microsoft-Windows-Subsystem-Linux` + `VirtualMachinePlatform`** via silent elevation (DISM, both exit **3010 = success, REBOOT REQUIRED**). This PC = `bentacosrog\benta`; silent RunAs elevation WORKS here (ConsentPromptBehaviorAdmin=0) [[windows-silent-elevation]].
- ⚠️ **Virtualization is OFF in BIOS** → WSL2 can't run. Use the **WSL1 route** (no BIOS needed): AFTER the reboot → `wsl --set-default-version 1` → `wsl --install -d Ubuntu` (comes up as WSL1).
- Then: apt Qt deps → build Skyscraper (Gemba fork, qmake) → restore `~/.skyscraper/{config.ini,artwork.xml}` from the bundle. **Creds are now `[REMOVED]`** [[ragnarok-screenscraper-creds-current]] — NOT the old [REMOVED].
- Then scrape **ngpc + tg16** (card games ≠ master, no art exists) via bridge `E:\_cardscrape` → `deploy_transfer.pl`/`deploy_back` onto card **D:**. One scraper at a time (shared quota) [[ragnarok-scrape-quota-and-media-optimization]].

Links: [[ragnarok-card-art-fill-state]] [[ragnarok-0803-deploy-scrape-to-card]] [[ragnarok-0803-pc-dedup-skyscraper]] [[NEVER-GUESS-verify-or-dont]]
