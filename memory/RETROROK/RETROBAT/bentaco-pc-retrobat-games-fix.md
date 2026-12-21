---
name: bentaco-pc-retrobat-games-fix
description: "FIX (verified 8/7) for RetroBat showing only ~14-46 games instead of his full ~30k library. FOUR stacked causes: (1) games are on E:\\roms, there is NO D: drive; (2) gamelists had broken WSL Linux paths /mnt/f/roms/ -> rewrite to relative ./; (3) ParseGamelistOnly=true strangled the count -> set FALSE (folder-scan); (4) es_systems_custom.cfg interfered -> delete it. After all 4, his 30,000 games showed."
metadata: 
  node_type: memory
  type: project
  originSessionId: 4fad30ac-c8d0-40b8-868d-e358c5a7848e
  modified: 2026-08-07T04:14:14.301Z
---

# ✅ RetroBat FINALLY shows all ~30k games (2026-08-07) — the 4-part fix

Symptom: RetroBat/EmulationStation showed only ~14-46 games and ~2 systems instead of his full ~30,000-game, 36-system library. Root cause was FOUR things stacked — fix ALL of them:

1. **Wrong drive.** His PC games live on **`E:\roms`** (the master). There is **NO D: drive** (D: was the removable GameCard, not present now; F: = empty OS card). My junctions pointed at D: = dead. FIX: re-point all junctions `C:\RetroBat\roms\<retrobatname>` -> `E:\roms\<FolderName>` (human names WITH spaces: `SNES`, `Sega Genesis`, `Sony - PSX`, `turbo grafx-16`, `SNK - NEO GEO`, etc. -> need quotes). Script: `C:\RetroBat\make_links2.bat`.
2. **Broken gamelist paths.** `E:\roms` gamelists were scraped in WSL and stored absolute Linux paths `<path>/mnt/f/roms/SNES/game.zip</path>` -> invalid on Windows -> nothing resolves. FIX: `perl -i -pe 's{/mnt/f/roms/[^/<>]*/}{./}g'` on every `E:\roms\*\gamelist.xml` (backed up `.bak-winfix`) -> relative `./game.zip` (valid on Windows AND Linux).
3. **`ParseGamelistOnly=true` strangled the count** (loaded only 14/46). FIX: set **`ParseGamelistOnly` value="false"** in `C:\RetroBat\emulationstation\.emulationstation\es_settings.cfg` -> ES folder-scans files directly. **THIS was the final piece that made all 30k show.**
4. **`es_systems_custom.cfg`** I had added (for snesh) interfered — RetroBat forum confirms custom es_systems cfgs break game loading. FIX: deleted it.

Notes: gamelists validate clean (xmllint = 1562 SNES `<game>`, 939 real .zip files — extra entries are deduped-away games). E:\roms master games are `.zip` (the card D: was `.7z`). RetroBat re-sorts es_settings.cfg on launch but preserves values. Have Cole check the SNES *system*, not the "All Games" collection.

Left to confirm: box-art rendering + game launching across all systems.
Links: [[bentaco-pc-retrobat-setup]] [[ragnarok-newpc-drive-map]]
