---
name: ragnarok-ram-1gb-4gb-zram
description: "HARD FACT: RG43V is 1GB physical RAM + 4GB ZRAM. NOT a 4GB RAM board. The honest-RAM line reads 1024 MB RAM first, then 4096 MB ZRAM."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T11:55:01.389Z
---

# 🧠 RG43V RAM = 1GB physical + 4GB ZRAM. Confirmed by Cole 2026-07-27.

The device has **1024 MB (1GB) physical RAM** and **4096 MB (4GB) ZRAM**. A previous
note called this "a 4GB RAM board" — **that was WRONG** and it made me fake the rehearsal
rig with `RAG_FAKE_PHYS_MB=4096`, so the sliders-window RAM line showed "4096 RAM + 1024
ZRAM" — backwards. Cole caught it: *"I specifically stated I wanted the real RAM size
first then ZRAM and you did it the other direction."* He confirmed **yes** to 1GB RAM + 4GB ZRAM.

## The honest-RAM line format he approved (sliders / Ragnarǫks Reiði window)
```
1024 MB Vinnsluminni + 4096 MB ZRAM / 1024 MB RAM + 4096 MB ZRAM
```
- **Number → MB → label** (not "megabytes"; label AFTER the number).
- **RAM first, then ZRAM.** Both sides of the `/`.
- Norse label = `Vinnsluminni`, English = `RAM`; `ZRAM` same both sides.
- The engine reads these **LIVE** (physical RAM from `/proc/meminfo` via `ragPhysRamMB()`,
  ZRAM from `/storage/.config/ragnarok/zram.size`). Code is correct; only the RIG mask was wrong.
- Rehearsal rig must use `RAG_FAKE_PHYS_MB=1024` and a zram.size of `4096` to match reality.

Related: [[ragnarok-max-clocks-2592-4266]] (4266 is the RAM CLOCK/speed, NOT capacity — don't
confuse the two again). [[ragnarok-never-substitute-his-numbers]] — this was exactly that trap.
