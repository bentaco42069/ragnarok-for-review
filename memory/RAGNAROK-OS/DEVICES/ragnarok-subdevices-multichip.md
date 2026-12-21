---
name: ragnarok-subdevices-multichip
description: "How ROCKNIX ships multiple boards per image (SUBDEVICES + dtb-select), why it's chip-family-bounded, and the RK356X rk3566 dead-weight trim (2026-07-27)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-08-04T14:42:02.339Z
---

**SUBDEVICES is auto-derived, NOT hand-set.** `distributions/ROCKNIX/config/functions` runs `xmlstarlet //rocknix/${DEVICE}/*[@mkimage_options]` over `projects/ROCKNIX/config.xml`. So the subdevice list == the child elements under `<DEVICE>` in that XML. The `devices/RK356X/packages/u-boot` dispatcher loops `${SUBDEVICES}` and builds + ships EVERY one's loader into `/usr/share/bootloader`; `scripts/image` + `bootloader/mkimage` write only the ONE chosen `SUBDEVICE` to sector 64.

**2026-07-27 trim:** edited `<RK356X>` in config.xml to **RK3562 only** — removed the `<RK3566-Specific>` (powkiddy x55/x35…) and `<RK3566-Generic>` (rgb10/20/30…) child blocks. They were other vendors' rk3566 handhelds shipping dead-weight rk3566 idbloader/u-boot.itb/resource/uboot.bin (wrong chip, never written to an rk3562 card, needless revert risk). Verified: `SUBDEVICES`→"RK3562", XML VALID, RG43V write path unaffected. The two now-unused `u-boot-RK3566-Generic/` + `u-boot-RK3566-Specific/` package dirs still physically exist but are never built (offered to delete; harmless either way). Left the standalone top-level `<RK3566>` device intact.

**Every charge/eMMC bootloader file is in `devices/RK356X/packages/u-boot-RK3562/`** (downloads stock EmuELEC `bootloader_area.img`+`uboot_partition.img`; `prebuilt/` = chargefix-uboot.img, MiniLoaderAll.bin, rocknix-uboot-REVERT.img, rk3562_ddr_*.bin). NONE were in the rk3566 pkgs. See [[ragnarok-chargefix-bootloader]] [[ragnarok-emmc-never-wipe]].

**THE RULE (his "massive win"):** one card = one chip's boot blob — the DDR init at sector 64 is chip-specific and can't be shared. So multi-board works only WITHIN a chip family, never across. Payoff: the **RK3326 build can cover R40XX + R36S in ONE image** (both rk3326, differ only by DTB) via this same SUBDEVICES + dtb-select pattern — no separate builds. RG43V (rk3562) stays its own image; rk3562 and rk3326 can never share a card. [[ragnarok-multidevice-plan]]

## 🔁 RE-VERIFIED 2026-08-04 (full trace from the real build tree) + paste-ready spec
Full clean spec for Google/paste at **`F:\Files\Ragnarok-Multichipset-Spec.md`**. Exact pieces:
- **`projects/ROCKNIX/config.xml`** = master board registry. Top-level families: H700, RK3326, RK3326S, RK3399, RK3566, **RK356X**, RK3588, S905, S922X, SDM845/SM8250/SM8550/SM8650. Our line: `<RK3562 mkimage_options="dtb,extlinux,uboot,rk356x_dtb_select" fdt="device_trees/rk3562-rg43v-v1.dtb" fdt_type="fdt">`. RK3326 uses `rk3326_dtb_select`, `fdt_type="fdtdir" fdt="/"`.
- **`distributions/ROCKNIX/config/functions:264`** derives it: `SUBDEVICES=xmlstarlet //rocknix/${DEVICE}/*[@mkimage_options]`.
- **`devices/RK356X/packages/u-boot/`** dispatcher loops `${SUBDEVICES}` → copies each board's `bootloader_area.img`+`uboot_partition.img`+`${SUBDEVICE}_uboot.bin` into **`/usr/share/bootloader/`**.
- **`devices/RK356X/packages/u-boot-RK3562/`** = our blobs. (`u-boot-RK3566-Generic/`+`-Specific/` still on disk, never built.)
- **`devices/RK356X/packages/rk356x-dtb-select/dtb_selector.py`** = on-device DTB picker (remounts `/flash`, picks `device_trees/*.dtb`; ships Windows Dtbselect.bat/.ps1/.exe too).
- **`devices/RK356X/bootloader/rkhelper:61`** writes the loader: `dd if=idbloader.img of=uboot.bin bs=512 seek=0 conv=fsync,notrunc` = the chip-specific DDR-init.
- **`bootloader/update.sh`** flash-time: `[ "$DT_SOC" = "rk3326" ] && DT_LOC=$BOOT_ROOT || DT_LOC=$BOOT_ROOT/device_trees` (rk3326 DTBs at boot root; rk3562 in device_trees/).
- **Built image `/usr/share/bootloader/`:** RK3562_uboot.bin, bootloader_area.img, uboot_partition.img, device_trees/, overlays/ (rk3566-undervolt-cpu-l1/l2/l3.dtbo), chargefix/ (MiniLoaderAll.bin, bootloader_area.STOCK-920MHz.img, rocknix-uboot-REVERT.img), rk356x-dtb-select, update.sh.
- **RK3562 DTBs:** rk3562-rg43v-v1.dtb (RG43V primary), rk3562-rg43v.dtb, rk3562-rg43h.dtb, rk3562-rg43h-v1.dtb, rk3562-rg52mini.dtb, rk3562-rg52mini-v1.dtb. Boot: UUID=2807-5642, console=ttyS2,1500000.
⚠️ AI blueprints garble this HARD (call RG43V "RK3566", fake `UUID=RAGNAROK-CORE`, `console=ttyFIQ0`, `find -delete` the DTBs) = would BRICK it. The concept (multi-board dir) is REAL and ours; the specifics from AI are wrong. [[dont-dismiss-what-cole-sends]]
