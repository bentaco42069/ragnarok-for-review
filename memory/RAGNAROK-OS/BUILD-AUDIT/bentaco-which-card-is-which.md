---
name: bentaco-which-card-is-which
description: "Which physical disk is which — the 512GB GameCard (378GB of games, NEVER touch) vs the 238GB OS card that gets flashed"
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-08-05T09:32:19.447Z
---

**Assert disk identity IMMEDIATELY before any write — drive letters and disk numbers shift every time he replugs the dock or a reader.** Identify by **label + size + content**, never by a remembered number.

**🎨 2026-08-05 — THE RELIABLE TELL IS COLOR.** Both cards are 512GB ("five twelves") — size alone won't save you. **BLACK card = OS/flash card. BROWNISH card = GameCard (his games).** Cole confirmed this the hard way: he had the BLACK OS card in the reader and panicked his games were "gone" — the OS card holds only an empty rom-folder skeleton (0 games), his real library is on the brownish GameCard. On 8/5 the GameCard mounted **E:** (477GB, 439GB used, ~32,886 games). Always confirm by finding the drive that actually has games, never by letter.

**🧹 2026-08-05 — GameCard DEDUP DONE (the "cleansing").** Removed region/version doubles US-first (keep USA>World>Europe>Japan, `[!]`>plain>bad, newest rev; multi-disc + `.chd`/`.m3u`/`.gdi` companions kept whole). 2,843 games deduped, 0 USA copies touched (scanner/mover: scratchpad `dedup_scan.py`/`dedup_move.py`; move log `F:\Files\GameCard-Doubles-MOVES.log`). ⚠️ I first PARKED them in a quarantine folder — Cole was pissed: he said **GET RID of them like last time (Recycle Bin), he does NOT want dupes taking space on the card.** So then **RECYCLED them off the card** (`recycle_dupes.py`, SHFileOperation FOF_ALLOWUNDO): **4,095 files / 13 GB removed, card space reclaimed** (38.7→51.7 GB free). Only redundant region/version copies removed; each game's kept (USA) copy stays. Recovery = the move log + master F:\roms. LESSON: when he says "get rid of doubles like last time," he means REMOVE (Recycle Bin), not quarantine. Then **cleaned the card gamelists** so removed dupes don't show as ghost/blank tiles (`clean_card_gamelists.py`, 3,920 ghost entries stripped, per-system counts matched the dedup 1:1 = proof it only removed dead tiles; backups `gamelist.xml.bak-ghostclean`; card art untouched). Card cleanse COMPLETE: deduped → dupes removed (13GB reclaimed) → lists cleaned. [[ragnarok-0803-pc-dedup-skyscraper]]

As of 2026-07-21 (dock + two SanDisk SDDR-B751 readers attached):

| Disk | Letter | Label | Size | Contents | Action |
|---|---|---|---|---|---|
| 4 | **I:** | **GameCard** | 476.8 GB | **107 folders, ~378 GB of HIS GAMES** | 🚫 **NEVER TOUCH** |
| 2 | F: | (none) | 3726 GB | ~1649 GB — his backups, `F:\Files`, the build outputs | 🚫 don't wipe |
| 3 | E: / H: | RAGNAROK / GAMES | 238.3 GB | p1 E: RAGNAROK 3 GB (OS boot, ~1.8 GB used) · p2 6.3 GB storage · p3 H: GAMES 229 GB **empty** | ✅ the OS card — this is the flash target |

**The OS card is ONE 238GB card with THREE partitions**, not two cards. Its H: GAMES partition is **empty** (verified 7/21: 0 folders, only Windows' `System Volume Information`) because that library never got filled — he confirmed it and the scan agreed. So a full flash of disk 3 is safe *right now*, but **re-verify H: is empty every single time** before flashing; the moment he loads games there, a full flash destroys them.

⚠️ He explicitly warned me off the 512GB card: *"Please don't touch my game card that has like almost 500 something gigabytes on there."* That card is the one [[gamecard-bios-state]] describes (its BIOS were trimmed to 641MB on 7/21) — note that memory calls it **drive E:**, which was true then and is **NOT** true now (E: is the OS card's boot partition today). **That is exactly why you re-check by label, not by letter.**

Delivery rule: write from **Windows, not WSL drvfs** ([[ragnarok-card-system-truncated]]), and verify the card's md5 against the **NEW build's** md5 — never against the card's own `.md5` sidecar, which compares old-to-old and gives a false PASS ([[NEVER-GUESS-verify-or-dont]]).
