---
name: gamecard-bios-state
description: "His 512GB SanDisk Extreme game card (drive E), which systems have games, and the trimmed BIOS state"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9f9a8cc7-e141-49fa-aa4c-b8ee9ef00460
  modified: 2026-07-21T16:48:17.708Z
---

His **512GB SanDisk Extreme "GameCard" = drive E:** (476.8 GB exFAT, ROCKNIX/Ragnarok layout: per-system rom folders + central `E:\bios`). Not the OS card ([[os-card-has-no-games]]). NEVER wipe it.

**Master BIOS source stays full & untrimmed at `F:\roms\bios`** (2847 files, ~1.17GB, organized central-bios style: root files + subfolders dc/, PPSSPP/, kronos/, Mupen64plus/, neocd/, fbneo/, etc.). That's the source for any future card — leave it whole. His trimming belief was wrong: the source was NOT pre-trimmed, and the card already had the FULL set copied on. ROCKNIX/Ragnarok uses ONE central `roms/bios`, not per-system BIOS ([[ragnarok-romfolder-button]]).

**2026-07-21: trimmed E:\bios to only systems-with-games + 2 he's stocking.** Was 1175MB → now **641MB / 493 files**, E: at ~123.6GB free. Deleted BIOS for EMPTY systems: pcsx2(PS2), dolphin-emu(GC/Wii), emutos/falcon30/st/ste/tt030(Atari ST), np2kai(PC98), quasi88(PC88), + files dsi_bios7/9/firmware/nand (the 480MB DSi), BIOS.col, bios.min, pcfx.rom, disksys.rom, tos.img. **KEPT per his ask: neocd (Neo Geo CD) + all 3DO bios (panafz*/goldstar/sanyotry/3do_arcade_saot) — he's getting games for those two.** Verified none of the removed BIOS were shared with a system that has games; all game-system BIOS intact.

**The 31 systems that have games on E: (get BIOS):** arcade, fbneo, cps1/2/3, neogeo, psx, psp, dreamcast, saturn, segacd, sega32x, genesis, mastersystem, gamegear, nes, snes(+snesh), n64, gb, gbc, gba, nds, atari2600/5200/7800/800/jaguar/lynx, tg16, tg16cd, ngpc. Everything else on the card is an empty skeleton folder.
