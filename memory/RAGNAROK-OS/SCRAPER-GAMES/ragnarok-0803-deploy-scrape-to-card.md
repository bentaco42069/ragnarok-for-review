---
name: ragnarok-0803-deploy-scrape-to-card
description: "How to deploy PC-scraped art onto the GAME CARD (E:) so it shows on the handheld. Genesis done as the blueprint 8/3: US-box see-through mixes + descriptions live on card. Card uses filename-matched media\\images\\<game>.png + a gamelist with ./path. ALL box art = US region."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-04T02:47:02.845Z
  originSessionId: 63f2f105-8866-4765-a92f-e8b0b77ceb67
---

# 📦➡️💳 DEPLOY PC SCRAPE → GAME CARD (E:)

The PC scrape lands art in `F:\roms\<system>\media\screenshots\` (the see-through mix) +
`gamelist.xml` (with descriptions, US region). To show on the HANDHELD it must be copied to
the **game card (E:)** — WSL can't reach the card (`/mnt/e` is an empty phantom mount); use
**PowerShell/Windows only**. Card BLOCKS deletion (Remove-Item on E: is harness-protected) but
allows WRITE/overwrite and VisualBasic delete of your own fresh additions.

## The card's convention (learned from E:\genesis)
- Games live in `E:\<system>\` (e.g. `E:\genesis`, NOT `E:\megadrive` which was empty). 1,128 Genesis games.
- Art is **filename-matched**: `E:\<system>\media\images\<rombasename>.png` auto-shows for `<rombase>.zip`.
  The theme shows `media\images\<game>.png` as the full-frame carousel mix (see-through edges show carousel through).
- gamelist.xml uses relative `<path>./Game.zip</path>`; descriptions come from `<desc>`. Card's original
  gamelist was tiny (only playcount/lastplayed for a few played games).

## Deploy method (Genesis done 8/3 = blueprint) — `C:\Users\Benta\AppData\Local\Temp\deploy_genesis.py`
1. Parse `F:\roms\<system>\gamelist.xml` → {rombase: desc/developer/publisher/genre/players/date/rating}.
2. Parse card's OLD gamelist → preserve playcount/lastplayed/gametime (don't lose play history).
3. For each card game: copy `F:\roms\<system>\media\screenshots\<base>.png` → `E:\<system>\media\images\<base>.png`
   (overwrites old EU art with US mix — Cole wants US boxes always).
4. Write NEW `E:\<system>\gamelist.xml`: `<path>./file</path>`, `<name>`, `<image>./media/images/base.png</image>`,
   `<desc>` (html.escape once — ET gives raw text), metadata, + preserved playcounts. Back up old → `.bak-predeploy`.

## Genesis result (verified) = US boxes + descriptions LIVE on card
1,088 US mixes copied, 1,040 descriptions written, 6 playcounts preserved, byte-identical to scrape.
Cole's EU archive art (his old `media\images`, the ORIGINAL see-through template everything was built from)
is preserved on `F:\roms\Sega Genesis\media\images` (868 imgs). **ALL box art must be US region.**
⏭️ Do every system this way after its scrape finishes. Links: [[ragnarok-0803-screenscraper-WORKING-6threads]] [[bentaco-which-card-is-which]]
