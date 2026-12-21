---
name: ragnarok-emmc-never-wipe
description: NEVER blanket-wipe the eMMC — charge-while-off lives on from the ORIGINAL bootloader already on it. He stopped me doing exactly this.
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-08-06T07:32:48.159Z
---

# 🔴 A "GAMES" PARTITION ON A FRESH CARD = IT WAS NEVER CLEANLY FLASHED (his diagnosis, 2026-07-17)
A clean Ragnarok flash makes **exactly 2 partitions**: p1 RAGNAROK (3GB boot) + p2 storage stub (32MB, grows on first boot). **NO separate GAMES partition.** If a card shows 3 partitions with a big exFAT "GAMES"/EEROMS one, that partition is **LEFTOVER from a previous OS** (ArkOS/EmuELEC style) that Ragnarok got written OVER THE FRONT of — a mixed, half-overwritten card that boots wrong.
- **I misread this badly:** saw "GAMES 229GB" (229GB **FREE** = empty folder skeleton, no actual games) and spent 10+ min insisting he'd lose games that never existed, blocking a wipe he correctly wanted. **229GB *free* = empty. Read the free space before calling it "his games."**
- **Do NOT half-update a card** (copy new SYSTEM/KERNEL onto an old bootloader + old config) — that mismatch froze his boot. On a card that isn't a proven-clean 2-partition flash, do a **full raw flash** of the delivered image (overwrites MBR + all partitions → one clean layout). Silent-elevation raw write: `scratchpad/flash-full-card.ps1`, gate = DD-TEK USB reader 100-300GB not disk 0/1/2 (F: is disk 2, 3726GB). → [[windows-silent-elevation]]
- His words: *"the games file never should have been made because it never went through a flash or boot, so that games file was fucked up from the get go."* He was right.

# ⭐ KILLING THE STUCK 4.7 IS *THE* REASON THIS OS EXISTS — and it is UNSOLVED
> *"this option with 4[.7] being deleted ... that was the whole [reason] I asked you"* (2026-07-17)
> *"Do you think solve the main fucking issue that I want done with this OS — which is the whole reason I chose this OS to build"*

These AISLPC handhelds ship a **manufacturer-locked EmuELEC 4.7 bootloader on the eMMC that takes over**. Removing it is the entire point of the project. **I had this buried in section Q5 of the checklist as a GitHub-listing note** — so it fell out of every pass and he had to keep re-raising it. It is now ⭐1 at the TOP of `F:\Files\Ragnarok-Master-Checklist.md`.
**Status: DIAGNOSED 2026-08-06 on the live device (was UNSOLVED)** -> [[ragnarok-emmc-diagnosis-solved]]. Key: eMMC is PRISTINE stock 4.7, `mmcblk0boot0` is EMPTY (boot-partition theory dead), and the installer already carries a 7/27 GPT-hybrid fix -> Cole's "won't clear" predates that fix; it just needs a verified run. Below is the earlier (pre-diagnosis) analysis — some theories here are now superseded.** He says *"it's not seeming like it clears."* The install overwrites the front of the eMMC (sector 0 → end of p1 = loader@64 + u-boot@16384) with our chain. That is apparently not enough — **but the fix must be SURGICAL, not a wipe (below).**
**Next step:** read the real layout of the stock image **on his PC** (`F:\Files\RG43H_RGBox_EE4.7_20260427_EMMC_update.img`), diff it against what our install writes, find exactly what survives, remove only that.

# 🔴 NEVER BLANKET-WIPE THE eMMC — his rule, 2026-07-17

> **"No no you can't do a [wipe] of everything because like a bunch of the charging stuff lives on from the original bootloader"**

## What I did wrong
He said the eMMC install *"is not seeming like it clears"*. I theorised the stock **Android GPT's backup copy** (last 34 sectors, which a front-of-disk clone never reaches) was letting the 4.7 layout restore itself — and added `sgdisk --zap-all` + `wipefs -a` + zeroing the backup GPT to the installer. **He stopped me before it built.**

## Why that would have been catastrophic
**Charge-while-off is INHERITED from the original bootloader that is already on the eMMC.** His ChargeFix kit *is* the **stock** MiniLoaderAll + the **stock** EmuELEC 4.7 u-boot → [[ragnarok-chargefix-bootloader]]. A blanket wipe destroys his **#1 feature**, on the **one chip that cannot be re-flashed from a card** (needs MASKROM + RKDevTool).

## The rule
- ⛔ NO `sgdisk --zap-all`, NO `wipefs -a`, NO zeroing the backup GPT — **guarded in [[ragnarok-preflight-script]]**, which FAILS if a blanket wipe reappears.
- ✅ The install stays a **front-of-disk clone from sector 0**: `dd if=$SRC_DISK of=$DST_DISK bs=1M count=$DD_COUNT` (DD_COUNT from P1_END) → covers sector 64 + 16384 + all of p1; the eMMC inherits the card's extlinux/DTB. Only UUIDs are rewritten after. The one `seek=64` overwrite is fenced to `RK3326*` (not his chip).
- ✅ **RESOLVED 2026-07-17 — the install DOES clear the 4.7.** `rag-emmc-realtest.sh` (root) attaches a fake eMMC with the real stock layout + our real image as **loop devices** and runs the installer's OWN dd/parted/mkfs/mount. Read back: stock uboot@16384 / trust@24576 / EMUELEC@32768 / STORAGE **all CLEARED**; Ragnarok boots (sector 64=RKNS, 16384=d00dfeed); partition table is Ragnarok's; extlinux DTB = rk3562-rg43v-v1; his .config (cpu.max) + connman WiFi cloned. **Only survivor = stale EEROMS bytes at sector 6848512, now INSIDE the new STORAGE ext4 (unreferenced, not a partition, not bootable) — cannot restore the 4.7.** He never saw it work because every card was unbootable (sector-64 zeros) until today, so the installer never ran.

## 📐 THE REAL STOCK 4.7 LAYOUT (read 2026-07-17 from HIS files — do not re-derive)
`F:\Claude\tools\RG43V_flash\stock_unpacked\` = `boot.bin` (469,440 = MiniLoaderAll) + `firmware.img`.
Its own cmdline gives the layout:
```
uboot   @ sector 16384 (0x4000)  4MB     <- two FIT copies: 16384 AND 20480
trust   @ sector 24576 (0x6000)  4MB
EMUELEC @ sector 32768 (0x8000)  1GB  bootable
swap    @ sector 2129920 · STORAGE @ 2654208 · EEROMS @ 6848512 (grow)
```
**The stock eMMC is NOT GPT and NOT MBR** — `fdisk` finds no table, sector 0 has no `55aa`. It is a **Rockchip parameter (PARM) layout**. My `sgdisk --zap-all` was aimed at a GPT **that does not exist on this chip**.

**Ours (verified in the shipped .img):** sector 0 = MBR `55aa` · 64 = `RKNS` · 16384 + 20480 = `d00dfeed` · **24576 = ZEROS** · 32768 = FAT32 (p1 → 6324223 ≈ 3G) · p2 32M (installer regrows it to fill the eMMC + mkfs.ext4).

### ❌ TWO THEORIES DISPROVED — do not chase either again
1. **"A surviving backup GPT restores the 4.7"** — there is no GPT at all. Dead.
2. **"We zero the stock `trust`/BL31 at 24576 and break secure firmware"** — **false**: our u-boot FIT identifies as **"FIT Image with ATF/OP-TEE/U-Boot/MCU"** (atf-1/2/3 = ARM Trusted Firmware **inside** the FIT). No separate trust partition is needed — which is why his kit is only MiniLoaderAll + uboot.img, with no trust blob. The zeros are correct.

### ⬜ STILL UNEXPLAINED: what actually survives
On paper the install covers stock's uboot/trust/EMUELEC (clone 0→end-of-p1) and reformats swap/STORAGE/EEROMS (p2 regrow + mkfs). **He says it still does not clear — believe him.** The answer is not in the image; it is in **what the eMMC looks like AFTER an install**. Next: dump the eMMC's first sectors + partition list on the device post-install and diff against the layout above.

## 🔑 THE REFERENCE IS ON HIS OWN PC — he had to remind me
> *"You already have all the info — remember asshole, you make copies of all of it on my PC"*

- `F:\Files\RG43H_RGBox_EE4.7_20260427_EMMC_update.img` — **the full stock EE4.7 eMMC image**. Read ITS real layout (GPT vs MBR, partition names, where the charge pieces live) instead of theorising.
- `F:\Claude\tools\RG43V_flash` · `F:\Claude\BT_archive` · [[ragnarok-art-inventory]]
**Before inventing a theory about his hardware, check what he already gave me.**

He is right about this hardware every single time → [[ragnarok-my-flaws]], [[bentaco-do-not-say]].
