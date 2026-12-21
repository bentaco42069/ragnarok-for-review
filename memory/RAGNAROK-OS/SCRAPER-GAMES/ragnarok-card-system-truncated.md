---
name: ragnarok-card-system-truncated
description: "The RAGNAROK card's SYSTEM was TRUNCATED (143MB vs the real 2.05GB) = a failed prior write = won't boot. How to deliver it correctly (extract from tar, verify md5, write via Windows NOT WSL drvfs). Delivery NOT finished."
metadata: 
  node_type: memory
  type: project
  originSessionId: d088c381-eb9b-4c0c-a74f-e6c66a264f51
---

# 🩹 CARD SYSTEM WAS TRUNCATED — the real delivery (found 2026-07-19)

His RAGNAROK OS card = drive **E:** (FAT32, 3GB, label RAGNAROK). Games = **H:** GAMES (exFAT, 229GB) — **NEVER touch H:.** The card's `SYSTEM` file was only **143.6MB**; the REAL SYSTEM from the batch-3 build is **2.05GB** (`2,200,449,024` bytes). So the card carried a **truncated/failed write** = a partial OS that can't boot. Prime suspect for the original truncation = a WSL drvfs write to the removable FAT32 card choking mid-copy.

## The build's real components (batch-3 tar)
`/home/builder/aurknix-build/target/Ragnarok-BT-OS-RK356X.aarch64-20260718.tar` →
`.../target/SYSTEM` (2.05GB) + `KERNEL` (~40MB) + `SYSTEM.md5`/`KERNEL.md5` + device_trees. (RK3562 = his chip; RK3566 = wrong chip, don't ship.)

## Correct delivery — NOT finished (kept getting interrupted)
1. Extract SYSTEM+KERNEL+md5 from the tar to **F:** (fast SSD): `/home/builder/rag-card-extract.sh` → `F:\Files\rag-card-deliver`, verifies md5 vs the build's own checksum.
2. Write to the card **via Windows (robocopy / Copy-Item), NOT WSL drvfs** — the drvfs write is the likely truncator. Verify `Get-FileHash` on E: after.
3. Edit the card's `E:\extlinux\extlinux.conf` to **drop `console=tty0`** (boot-splash black-streaks fix → [[ragnarok-black-streaks-rootcause]]).
2.05GB SYSTEM + 40MB KERNEL fit the 3GB card (2.8GB free after clearing the 143MB stub). Can't test-boot until his RG43V hardware works. Links: [[ragnarok-idbloader-sector64]] [[apply-fixes-be-proactive]] [[ragnarok-upgrade-batch-0718]].
