---
name: ragnarok-idbloader-sector64
description: THE BOOT BUG — every RK3562 image we built had zeros at sector 64 and could never boot. Fixed with dd skip=64. Also the cardless-eMMC + /storage clone.
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

# 🔴 THE BOOT BUG: every RK3562 image we ever built had ZEROS at sector 64 = unbootable

**Found 2026-07-16 when he asked "did you make sure we can take the chip out after installing over eMMC 4.7?"**

## Proof (from two images in the SAME build run)
```
RK3562 (his):      sector 64 = 00 00 00 00 ...   RKNS at sector 128, 1152
RK3566-Generic:    sector 64 = 52 4b 4e 53       <- RKNS, correct
```
**Rockchip's BootROM reads the IDB from sector 64.** Zeros there → SoC hangs **before u-boot ever runs** → the card looks dead and the unit falls back to the eMMC's stock 4.7.

## Root cause
`bootloader_area.img` (downloaded by `u-boot-RK3562/unpack()`) is a **dump of disk sectors 0..16384**: its first 64 sectors are the MBR/gap (**zeros**) and the **RKNS idbloader sits at FILE sector 64**. The package copied it into the 16MiB blob with **no skip**:
- blob sector 0 = zeros → mkimage `seek=64` → **disk sector 64 = ZEROS**
- blob sector 64 = RKNS → **disk sector 128** ✗
- worse: chargefix u-boot at blob 16320 **overwrote bootloader_area's tail**

## THE FIX — `dd ... bs=512 skip=64` (in `u-boot-RK3562/package.mk` makeinstall_target)
With skip=64 everything snaps into place:
- blob sector 0 = RKNS → mkimage seek=64 → **disk sector 64 = RKNS** ✓
- content = 16384 − 64 = **16320 sectors**, ending **EXACTLY** where the chargefix u-boot goes (blob 16320) → no clobber.
- **`16320` is the tell** — that constant only makes sense WITH the skip. It was always intended; nobody wrote it.
- This is precisely his **hardware-VERIFIED 7/12 fix**: `dd if=bootloader_area.img of=/dev/mmcblk0 bs=512 skip=64 seek=64` + `dd if=uboot_partition.img of=/dev/mmcblk0 bs=512 seek=16384`.
- Verify any image: **sector 64 = `524b4e53` (RKNS)**, **sector 16384 = `d00dfeed`** (u-boot FIT).

## 🚨 THIS PROBABLY CAUSED THE BLACK SCREEN I BLAMED ON MY CRLF BUG
He said *"my shit doesn't work now, it doesn't load — instead the 4.7."* Card fails to boot → falls back to eMMC 4.7. **That is exactly this bug's signature.** The CRLF bug was real and separately verified, but it was NOT why the card wouldn't boot. **Do not let one confirmed bug stop the search for another.**

# eMMC / "can I take the chip out?" — what's actually true
- **The installer DOES clone the bootloader.** `dd if=$SRC_DISK of=$DST_DISK bs=1M count=$DD_COUNT` copies from **sector 0** through p1's end (P1_END from `/sys/block/.../p1/start`+`size`), which **includes sector 64**. My first read ("it writes no bootloader at all") was **WRONG** — the `case "${HW_DEVICE}" in RK3326*)` branch is a *separate* special case (a UART5 u-boot variant), not the general write.
- So cardless-eMMC was broken **because the SD image itself was broken**. **The skip=64 fix repairs SD and eMMC together.**
- ✅ **`/usr/share/bootloader/RK3562_uboot.bin`** (16MiB) carries the **retuned 1560MHz DDR + the charge-while-off u-boot** — verified. So an eMMC install now inherits both.

## ✅ FIXED: the installer wiped his setup
`Install Ragnarok to EMMC.sh` does `mkfs.ext4 -F -L STORAGE ${DST_DISK}p2` = **a brand-new empty partition**. Nothing copied `/storage`, so pulling the card booted the unit at **factory defaults** (no WiFi, no tuning) — he had to hand-fix this after every install on 7/12. Now baked in as **"Step 5"**: mounts `${DST_DISK}p2` and copies `/storage/.config` + `/storage/.cache/connman`, guarded (`set +e`) so a mount failure warns instead of aborting.

## Install order still matters (his rule, proven 7/12)
**Flash stock via RKDevTool FIRST, then run Install-to-eMMC from the booted card OS.** A raw-blank chip makes the installer half-fail. And **never soft-reboot** this unit (`systemctl reboot` hangs) — menu shutdown + manual power-on.

See [[rg43v-ddr-speed]], [[ragnarok-chargefix-bootloader]], [[ragnarok-crlf-boot-bug]], [[r40xx-darkos-status]].
