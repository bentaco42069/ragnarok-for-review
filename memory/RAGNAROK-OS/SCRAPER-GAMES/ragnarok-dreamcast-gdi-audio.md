---
name: ragnarok-dreamcast-gdi-audio
description: "Crazy Taxi 1/2 and Giga Wing 1/2 on Dreamcast: the .chd versions LOSE the CDDA music tracks. Use the GDI dumps (with .raw audio tracks) instead. He asks me to 'look this up' each time."
metadata:
  node_type: memory
  type: reference
  originSessionId: 15f4aa7d-205d-4d82-83ad-a579568a4e39
---

# 🎮 DREAMCAST audio fix — Crazy Taxi + Giga Wing need GDI, not CHD

His Dreamcast games **Crazy Taxi 1 & 2** and **Giga Wing 1 & 2** have in-game CDDA (redbook) music. The compressed **`.chd`** rips of these **drop/mangle the audio tracks** → missing music. The fix is to use the **GDI dumps** (a `.gdi` + `track01.bin`, `track02.raw`, … — the `.raw` files ARE the music), each in **its own folder** inside `Sega - Dreamcast` (tracks would collide if loose).

Done 2026-07-17 in `F:\roms\Sega - Dreamcast`:
- Replaced `Crazy Taxi (USA).chd` / `Crazy Taxi 2 (USA).chd` and `GigaWing (USA).chd` / `GigaWing 2 (USA).chd`
- with the v1.004 / v1.001 GDI folders (~1.1 GB each, Giga Wing has 12 tracks incl. 9 `.raw` music). Bad CHDs + source zips deleted.

He references this as "you did this before" — now it's saved. If any other Dreamcast game has missing music, same fix: swap CHD → GDI-with-tracks. His master ROM library is `F:\roms`; the games card is drive **I:** (root = /storage/roms, BIOS in `I:\bios`). See [[rg43v-games-card]].
