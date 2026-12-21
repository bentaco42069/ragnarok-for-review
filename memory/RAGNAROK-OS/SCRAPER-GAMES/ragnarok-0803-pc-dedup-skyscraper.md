---
name: ragnarok-0803-pc-dedup-skyscraper
description: "PC-side (F:\\roms) work 8/3: Skyscraper BUILT on the PC in WSL + master ROM library DEDUPED. Skyscraper v3.20.2 at /usr/local/bin, ~/.skyscraper has Cole's approved artwork.xml (the Crazy Taxi 2 see-through mix) + region=us. Dedup done: 2,377 dupes recycled (6.13GB), 0 games lost. Neo Geo folders merged. Next = SCRAPE every system."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-12T15:46:08.703Z
  originSessionId: e5059ec0-e5e3-4e0f-aec5-d150b148f7d5
---

# 🖥️ PC-SIDE SKYSCRAPER + DEDUP (2026-08-03)

This is the **PC side** (F:\roms master library, ~34k games). A parallel instance does the
handheld's scrape buttons. Pipeline Cole ordered: **dedup every folder → scrape everything**
(scrape gives every game its real on-screen name + the see-through mix). Do NOT rename arcade
files — MAME/FBNeo/Neo Geo find games by the cryptic short name (`mslug.zip`); renaming BREAKS
them. The SCRAPE is the rename (gamelist `<name>` shows "Metal Slug", file stays `mslug.zip`).

## ✅ Skyscraper INSTALLED on the PC (WSL Ubuntu-24.04)
- Built from github.com/Gemba/skyscraper (qmake project, NOT cmake). Needs `qtbase5-dev
  qtbase5-dev-tools qt5-qmake qtchooser qtdeclarative5-dev libqt5svg5-dev` — qmake at /usr/bin/qmake.
- Binary: **/usr/local/bin/Skyscraper v3.20.2**. Config: **/root/.skyscraper/** (WSL runs as root).
- `~/.skyscraper/artwork.xml` = Cole's APPROVED template (matches his Crazy Taxi 2 screenshot,
  upload b2f13008): screenshot `align=center valign=top` (flush TOP, thin see-through L/R/bottom
  margins), cover `align=left valign=bottom` (box bottom-left), wheel `align=right valign=bottom`
  (logo bottom-right). System name top-right + scrolling description = THEME, not baked in.
  The image is a LAYOUT template only — each game gets its OWN screenshot/box/logo/name.
- `~/.skyscraper/config.ini` → `region="us"` (Cole rejected PAL/French boxes; us is mandatory).
- Platform data present: peas.json, aliasMap.csv, mameMap.csv, screenscraper_platforms.json.
- Two-pass scrape per system: gather `-s screenscraper --region us` then build
  `-f emulationstation --region us -g <dir> -o <dir>/media`, flags `unattend,nobrackets,skipexistingcovers`
  (skipexistingcovers PROTECTS his hand-placed Genesis art). Map folder names → platform; skip `bios`.

## ✅ DEDUP DONE — 2,377 removed, 0 games lost
- His folder names are human ("Sega Genesis","Sony - PSX"), not Skyscraper platform names.
- **Neo Geo:** `neo-geo` + `SNK - NEO GEO` were the SAME cartridge system twice. Merged 8 unique
  into SNK (now **147 games**), recycled `neo-geo`. Neo Geo CD is SEPARATE, untouched.
- **Deleted 109 saves/states** (.srm/.sav/.state/.auto) — "somebody else's" saves bundled in
  downloads; Cole wants every game fresh. NOT his.
- **Dedup engine** (was scratchpad `dedup_analyze.py`): groups by normalized title; **only strips
  KNOWN tags** (region/lang/rev/dumpflag/disc) — any UNKNOWN parenthetical = a HACK/variant, kept
  as its own game (713 original+hack pairs KEPT). Region scoring USA>World>Europe>Japan. CD
  track-fragments (track01.bin etc.) NEVER file-deduped (Dreamcast games = folders of tracks).
- Removed to **Recycle Bin** (reversible, Cole hates quarantine folders; "if same exact game get
  rid of it"). Categories: C1-exact identical, C4 region/punct/format twins, C3 non-English (English
  kept), C2 proto/beta. **6.13 GB.** Library 45k→**42,668 files**.
- **Record on his drive: `F:\roms\_DEDUP_REPORT\`** (dedup-report.md, removed-files.csv, needs-review.csv).
- **1,196 NEEDS-REVIEW left untouched** (same-name/diff-size, fan translations) — for Cole later.
- Safety verified: every removed file's game still has a surviving copy (name-based keeper audit;
  15 "missing keeper" scares all = inferior variant dropped for a better copy, 0 real loss).

## ✅ 8/12 RE-AUDIT — VERIFIED 0 GAMES LOST (Cole feared the dedup destroyed games)
Cole worried what the archived instance "actually deleted" + why he still sees dupes (3x Wolverine, Mario triples). Audited the REAL receipt, not the memory:
- **The `_DEDUP_REPORT` folder is in the RECYCLE BIN** at `E:\$RECYCLE.BIN\$R2OYSML\` (Cole deleted the folder; still fully readable): `removed-files.csv` (2,390 rows), `needs-review.csv` (1,196), `dedup-report.md` (373KB).
- **Drive re-letter CONFIRMED:** every removed path = `F:\roms\...`; that 4TB is now **E:** (current F: = a USB drive, no \roms). So the dedup ran on the library he has now. RetroBat lowercase folders (gb/snes/mame) JUNCTION to E:\roms human-named folders (Game Boy/SNES/arcade) — file counts match exactly.
- **PROOF (scratchpad analyze-dedup.py + verify15.py): 2,362/2,390 keepers verified present on E:\roms; 13 unmatched = regional BIOS (not games); 15 game edge-cases ALL hand-verified present** (Iron Soldier/Kasumi Ninja/Fight For Your Life/Super Cross 3D/Phase Zero/Ultra Vortek[kept full, dropped Beta]/Donkey Kong[kept World RevA]/DKC2[kept (U)(V1.1)[!], dropped VC]/Jaguar homebrew demos). **ZERO real game loss.** All removed files still in bin = restorable.
- **Why dupes REMAIN = the 1,196 needs-review the tool intentionally left:** 926 "same-name DIFFERENT-size" + 270 fan-translations. Piled in Game Boy(482)/GBC(407)/NES(219) — root cause = a **"GB official game ROM complete works" romset in a SUBFOLDER overlapping his loose GB/GBC games** (every game shows twice). This is the real remaining cleanup; it's the RISKY set (diff-size = maybe better dump), so it needs eyes, not a blind auto-delete. Options given to Cole: collapse the complete-works collection overlap / hand him the 1196 grouped / leave it.

## ⏭️ NEXT: scrape every F:\roms system (after Cole's go). bios folder = skip.
Links: [[ragnarok-0803-skyscraper-is-the-scraper]] [[ragnarok-only-used-systems]]
[[bentaco-which-card-is-which]] [[NEVER-GUESS-verify-or-dont]] [[actually-look-at-the-data]]
