---
name: ragnarok-card-art-fill-state
description: "8/5 night — filling box art on the GAME CARD (brownish 512GB, drive E:), NOT the master. KEY: card's game collection differs from F:\\roms master for some systems, so you must scrape the CARD's ACTUAL games, not deploy the master. snes DONE (113->1711). ~2059 games across tg16/ngpc/segacd/cps/arcade + n64/atari5200/nds gaps still bare. Pipeline + scripts bundled on F:. Continued on a NEW PC after wiping the old one."
metadata: 
  node_type: memory
  type: project
  originSessionId: 003e45ee-52d5-49ba-af76-d4c7b9a19a13
  modified: 2026-08-06T00:05:45.064Z
---

# GAME CARD box-art fill — state as of 8/5 night (continue on the NEW PC)

**Goal:** every game on the brownish 512GB GameCard (drive E:) shows box art + description, his composite look. See [[bentaco-which-card-is-which]] (black=OS, brownish=games), [[bentaco-master-is-off-limits-card-only]].

## The KEY discovery
The card's game collection is DIFFERENT from the `F:\roms` master for some systems (e.g. card snes = clean English No-Intro; master snes = numbered/Japanese "Rockman" set — only 106/1860 name-overlap). So **you CANNOT deploy the master's art to the card** for those — the games don't match. **You must scrape the CARD's actual games** (their real filenames) and push the art back.

## The proven pipeline (per system) — scripts in `F:\Files\Ragnarok-Skyscraper-Bundle\scripts\`
1. `copy_missing_full.py <sys>` — copies the card's games that LACK art (E:\<sys>) into `F:\_cardscrape\<sys>` (WSL can't read the card directly, so bridge via F:).
2. Skyscraper GATHER + BUILD on `F:\_cardscrape\<sys>` with `-s screenscraper --region us --flags unattend,nobrackets`, artwork.xml = his composite (screenshot+gamebox cover+wheel, 800x600). Builds art matched to the card's real names; region us auto-gives Japanese art for Japan-only games.
3. `deploy_back.py <sys>` — copies the new composite art onto the card (E:\<sys>\media\images) and MERGES descriptions into the card gamelist without losing existing (backs up `.bak-cardscrape`).

## DONE
- **snes: 113 -> 1711 art, 106 -> 1704 desc** (149 obscure titles ScreenScraper has no entry for -> generated-cover step at the end). Verified: card snes gamelist parses, image links resolve.
- Card deduped earlier (4088 dupes removed, 13GB reclaimed) + ghost tiles cleaned (3920). [[bentaco-which-card-is-which]]

## STILL BARE (~2059 games missing art) — run the pipeline on these
- ZERO art: **tg16 (228), ngpc (38), segacd (25), cps1, cps2, fbneo, arcade**
- Big gaps: **n64 (-218), atari5200 (-201), nds (-119)**, scattered in nes/gba/gbc/gamegear/dreamcast/3do/sega32x
- `snesh` (46) has art but 0 desc.
- Final step after scraping: GENERATE clean composite-style covers for whatever NO database has (mostly obscure), so nothing is left blank. Cole wants EVERY game to have a box.

## NEW-PC setup to continue (after wiping the old PC)
1. Plug in F: (travels with him) + the brownish GameCard. Confirm card drive by finding populated rom folders (letter changes — [[bentaco-which-card-is-which]]).
2. Install WSL (Ubuntu) + Skyscraper. Restore `~/.skyscraper/config.ini` + `[REMOVED]` from `F:\Files\Ragnarok-Skyscraper-Bundle\skyscraper\` (has his ScreenScraper creds `[REMOVED]` + the composite artwork). Cache is NOT needed (finished art already on F:; remaining games are fresh scrapes anyway).
3. Run the pipeline per bare system. Quota was 94k+ (plenty). ScreenScraper THROTTLES (~15-20s delays) — slow but hands-off; NOT a laptop-speed issue.
4. ⚠️ SHOW Cole one system as a test before doing all (he's burned by the box-art mess). [[stay-in-scope]]

Tonight's memory + session backed up to `F:\Files\claude-backup-night-20260805\`. Old PC being wiped; F: is external and travels.
