---
name: ragnarok-card-art-transfer-state
description: "The card box-art job is a TRANSFER of already-scraped master art (E:\\roms\\<Sys>\\media\\screenshots) onto the game card (D:\\<sys>\\media\\images), filename-matched — NOT a re-scrape. Tool: deploy_transfer.pl (in the bundle scripts/). Region rule refined 8/5: US box unless the game had no US release, then country-of-origin. atari800 done 8/5 night (3,135 art). Remaining transfers + 6 scrape-needed systems listed."
metadata: 
  node_type: memory
  type: project
  originSessionId: a4711c49-2433-455a-8cb6-e03a0b6311ec
  modified: 2026-08-06T05:54:11.029Z
---

# 🎴➡️ CARD ART = TRANSFER already-made master art (NOT re-scrape) — 8/5 night

Cole's actual pipeline (I had it wrong as re-scraping; he corrected me): the see-through composites for ~30k games are ALREADY scraped and sit in the **master `E:\roms\<Sys>\media\screenshots`**. The job is to **TRANSFER** them onto the **game card `D:\<sys>\media\images`**, matched by filename, + write a card `gamelist.xml` with `<image>`/`<desc>` (mirrors the genesis blueprint). [[ragnarok-newpc-drive-map]] [[ragnarok-0803-deploy-scrape-to-card]]

"Box art" in his words = the **scrape art = the whole see-through scene** (screenshot + cased cover + logo), not just the cover.

## 🎨 REGION RULE (refined 8/5 — supersedes "US always")
**US box by default; country-of-origin box ONLY when the game had no US release** (Japan-only / EU-only → its native box; never blank or a wrong US one). The existing master art was scraped `--region us` with origin fallback, so it already matches this. Cole confirmed this 8/5.

## 🛠️ TOOL: `deploy_transfer.pl` (saved in `E:\Files\Ragnarok-Skyscraper-Bundle\scripts\`)
`perl deploy_transfer.pl <CARD_DIR> <MASTER_DIR> [--commit]` — dry-run without `--commit`. READS master, WRITES ONLY the card; copies art on EXACT basename match only (no wrong-game art); NEVER overwrites an existing card image (protects hand-placed art); refuses to write under `/e/roms`; backs up any existing card gamelist. **Perl via Git Bash** — Python is NOT installed on the new PC, and the card is NOT reachable from WSL, so card writes must be Git Bash/Windows.

## 📊 PROGRESS (verified live off card D:, 8/5 night)
- Most systems already transferred by the laptop before it stopped: genesis, gb, gba, gbc, nes, snes(1711), psx, n64, dreamcast, saturn, psp, neogeo, neocd, atari2600/5200/7800, gamegear, mastersystem, 3do, sega32x, tg16cd, nds(partial).
- **atari800 DONE tonight: 3,135 art + 849 desc → `D:\atari800`** (verified; PNGs valid; master untouched).
- **Transfer-ready remaining** (art already in master): atarilynx (~70), atarijaguar (~49), segacd (~60), snesh (14); TOP-UPS nds (+~105), psx (+~25).
- **cps1/cps2/cps3/fbneo (447 games): DONE 8/5** — art WAS in master `E:\roms\arcade\media\screenshots` (MAME short names match 100%), so TRANSFERRED — no scrape needed. atarilynx(57)/atarijaguar(49)/segacd(25→"Sega Sega CD")/snesh(14)/psx(+25) also done.
- **ngpc + tg16: DONE 8/6 (scraped, no whole systems left bare).** After the reboot WSL2 Ubuntu-24.04 came up fine (virtualization ended up working), built Skyscraper at `/usr/local/bin/Skyscraper`, config+artwork in `/root/.skyscraper`. Scraped card's own games via bridge `E:\_cardscrape` (US region, his artwork.xml), dropped composites into card `D:\<sys>\media\images` (flat — existing gamelists already referenced them). **tg16 215/221, ngpc 37/38.** ~13 obscure tg16 + 1 ngpc have NO ScreenScraper entry (candidates for generated covers — his "every game a box" wish).
- ⚠️ Creds `[REMOVED]` **FAILED ScreenScraper login** on 8/6 (tool: "login error, continuing as unregistered") → ran GUEST mode (1 thread, ~30 min) which still worked. Verify exact user/pass/account status with Cole for registered/contributor speed [[ragnarok-screenscraper-creds-current]]. Skyscraper is now installed on this PC for any future scrapes.
- n64 / atari5200: master art already on the card; the card has extra games beyond the master that would need scraping.

Links: [[ragnarok-card-art-fill-state]] [[bentaco-master-is-off-limits-card-only]] [[NEVER-GUESS-verify-or-dont]]
