---
name: ragnarok-chargefix-bootloader
description: "Bentaco ALREADY made a charge-while-off bootloader kit with a README telling me to bake it in; my \"charges but won't boot\" claim was FALSE"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-07-31T12:47:22.002Z
---

**READ `C:\Users\Benta\OneDrive\Desktop\RG43V-ChargeFix-Bootloader\README-how-to-use.txt` BEFORE TOUCHING CHARGING.** He wrote it 2026-07-13. I never opened it, and spent 2026-07-16 telling him charge-while-off was impossible.

## The kit (his Desktop)
- `MiniLoaderAll.bin` (469,440 B, md5 d78d0868d1d0a9f87cc51d276d68c094) — stock loader / idbloader / SPL
- `uboot.img` (4,194,304 B, md5 ba36895d9e5f553834a22c5006185a92) — **stock EmuELEC 4.7 u-boot = the charge-while-off piece**
- `rocknix-uboot-REVERT.img` (4,194,304 B, md5 61fb71b96b32ab21dfa2a06fcf289571) — ROCKNIX's original, the UNDO
- Also: `F:\Files\RG43H_RGBox_EE4.7_20260427_EMMC_update.img` (full EE4.7 firmware), `F:\Claude\tools\RG43V_flash`

## MY CLAIM WAS FALSE — proven by `strings`
I wrote in `devices/RK356X/packages/u-boot-RK3562/package.mk` that the chargefix img is "a stock VENDOR/Android U-Boot FIT (fastboot/recovery only) with NO ROCKNIX distro-boot support -- it does not read extlinux.conf". **Wrong.** `strings uboot.img` shows **charge=2 AND extlinux=6** — it HAS `boot_extlinux=sysboot ... extlinux/extlinux.conf` and `scan_dev_for_extlinux`. `rocknix-uboot-REVERT.img` scores identically. **Delete that comment; it is misinformation I authored and then quoted back to him as fact all day.**

## Why it really failed to boot
Per his README it is a **TWO-PIECE CHAIN**: "The idbloader written by MiniLoaderAll.bin **+** the uboot.img **together** are the full stock power boot chain." A previous session wrote `uboot.img` **without its matching loader** → mismatched chain → no boot → I wrongly concluded charging and booting were mutually exclusive. **Both pieces must go together.**

## Bonus: it also fixes the drain / auto-power-on
README: the stock chain gives "charge-while-off, **and no auto-power-on when the charger is inserted while off**." That covers his drain-while-off complaint and the auto-power-on item (#57/O2) — **the BOOTLOADER decides this, nothing in the DTB.**

## ❌ I WAS WRONG ABOUT `rockchip,wakeup-config=<0x10>` — it is NOT the auto-boot bit
I recorded it here as the auto-power-on item, and my preflight then FAILed on it. **False.** It lives in the `rockchip-suspend` node, is read by `drivers/soc/rockchip/rockchip_pm_config.c` = **SUSPEND wake sources** ("GPIO, USB, SD..."), and that node is `status = "disabled"` anyway. Nothing to do with the charger.
**The real DTB charging properties** are in the charger node of `devices/RK356X/linux/dts/rockchip/rk3562-darkos.dtsi` (~line 290) and are already correct:
```
rockchip,uboot-charge-on = <1>;          <- charge while OFF, bootloader side
rockchip,android-charge-on = <0>;
rockchip,uboot-low-power-voltage = <3450>;
rockchip,screen-on-voltage = <3500>;
```
**Read the number, never grep the text** — dtc prints `<0x01>` and a grep for `0x1` does NOT match it. That typo cost a second false FAIL the same day.

## Manual apply (his documented method)
MASKROM = hold **Volume-Up + Power** while plugging USB. RKDevTool: Loader = `MiniLoaderAll.bin`; write `uboot.img` to the **uboot** partition at **0x4000 / sector 16384**.

## What to bake into the image
Current package writes `bootloader_area.img` → disk sector 64 and `uboot_partition.img` → disk sector 16384 (blob sector 16320) in a 16MiB blob. Replace with HIS pair (idbloader from MiniLoaderAll.bin @64 + uboot.img @16384). **Keep `rocknix-uboot-REVERT.img` as the documented undo.** Verify with `strings` that the shipped blob has BOTH `enter charging`/`charge animation` AND `boot_extlinux`.

## Also built 2026-07-16 (alternative path, works)
`/home/builder/rk-uboot` = rockchip-linux/u-boot next-dev. **`rk3562_defconfig` ALREADY has `CONFIG_CHARGE_ANIMATION=y` + `CONFIG_POWER_FG_RK817=y` + `CONFIG_DISTRO_DEFAULTS=y`** — charge AND distro-boot by default, confirming they were never exclusive. `u-boot.bin` (1,222,488 B) built OK with both. Build notes: needs `KCFLAGS="-Wno-error ..."` (vendor code vs newer GCC) and `CONFIG_FIT_SIGNATURE=y` (else `mkimage` fails: `image-sig.o` is gated by it at tools/Makefile:69). **SPL still fails** to link (`fit_image_verify_required_sigs`) — needs `CONFIG_SPL_FIT_SIGNATURE` set correctly. `/home/builder/rkbin` has `rk3562_bl31_v1.23.elf` + DDR blobs.

**Prefer HIS proven kit over my source build** — his is known to charge on this exact unit.

## ✅ 7/31 CHARGEFIX CHIP BUILT (SD card, NO rebuild, NO MASKROM — Cole's insight: it's a CARD write, not eMMC MASKROM)
**KEY: our SHIPPED image `Ragnarok-BT-OS-RG43V-V.072915061518.img.gz` has the WRONG u-boot baked in = `8b667457` (RG52 config, non-charging).** Our source `prebuilt/chargefix-uboot.img` IS the correct `ba36895` (RG43V charge config, byte-identical to the ChargeFix kit uboot.img + EmuELEC's) — but the shipped image was built with 8b667457 (build likely re-downloads the rg52mini-stock blob, overriding the local ba36895 — VERIFY package.mk PKG_VERSION="aislpc-rg52mini-stock").
**BUILT the fix without a rebuild:** spliced `ba36895` u-boot into a decompressed copy of the shipped image at **disk sector 16384** (kept our idbloader+DDR-4266 at sector 64), recompressed → **`F:\Files\RG43V-chargefix-test.img.gz`** (1.8GB; renamed off "Ragnarok" per Cole — do NOT put his OS name on test/spliced images). Verified: u-boot region md5 flipped 8b667457→ba36895. Script `scratchpad/make-chargefix-chip.sh`.
- Cole flashes it to an **SD card** (Etcher), boots, tests charge-while-off. ⏳ HW-CONFIRM PENDING.
- ⚠️ EXPECT front splash may be BLACK-till-axes (this = the 7/28 "our-idbloader + ba36895-uboot" MISMATCHED-pair state that lost the splash). Charging is the priority; if splash breaks, the CLEAN fix = fix the u-boot-RK3562 package to use ba36895 + full rebuild (pairs idbloader+uboot properly, keeps DDR+splash). Both u-boots are `U-Boot 2017.09-gf553c11` w/ charge-anim + `not-save-power-en` string; diff = embedded board DTB config.
- Both u-boots have `not-save-power-en` in strings but that's just the CODE; whether the board DTB SETS it is what matters (RG52 config vs RG43V config).

## ✅ 7/31 SPLASH-BLACK-ON-ba36895 = ROOT-CAUSED + FIXED IN SOURCE
The "ba36895 kills the front splash" (7/28) was NOT the bootloader's fault per se — it's that `packages/ragnarok/ragnarok-bios/sources/ragnarok-boot-progress` line 22 did `[ -e /dev/fb0 ] || exit 0`, i.e. it **BAILED instantly if the framebuffer wasn't up yet.** The charging u-boot (ba36895) hands off the display a beat LATER (kernel DRM inits the panel itself — `drm-logo base 0 size 0` = no u-boot fb handoff), so /dev/fb0 wasn't there when the service fired → whole splash skipped → black. **FIX:** wait up to ~10s for /dev/fb0 (bounded loop) before bailing. Cosmetic service, blocks nothing, can't wedge boot. So charging bootloader + splash now COEXIST.
**Package.mk confirmed CORRECT:** `u-boot-RK3562/makeinstall_target()` already does `if [ -f prebuilt/chargefix-uboot.img ]` → bakes in ba36895 (else falls back to downloaded RG52 uboot_partition.img). prebuilt/chargefix-uboot.img (ba36895) is present (dated 7/28 22:43) — the shipped image (7/28 22:00) just predated it by 43min → shipped 8b667457. So a FRESH BUILD = charging + splash + DDR-4266 (retuned idbloader). **BUILD KICKED OFF 7/31** (clean u-boot-RK3562 + ragnarok-bios, `make image`, bg task) — did NOT rebuild kernel, so the 017 gauge patch is NOT in this build (comes in a later full build). ⏳ verify build succeeds + Cole flashes to a card.

## 🔬 7/31 BLOB FORENSICS (examined both u-boots directly, `scratchpad/examine-uboot.sh`)
- **EmuELEC `uboot.img` (ba36895) = `U-Boot 2017.09-gf553c11-dirty` (Apr 24 2026)** — the RG43V's OWN factory u-boot. Has FULL display/DRM (Rockchip UBOOT DRM driver, VOP2, MIPI0/1 DSI, panel drivers) AND charge-animation ("Enable charge animation display", "Charge display", "Android charge mode", `-charge <soc> <von> <screenv>`). Boot logo loaded from a **RESOURCE** ("LOGO: %s", "/images/resource", "RESOURCE", "VP%d fail to load kernel logo").
- **Our shipped `chargefix-uboot.img` (RG52, 8b667457) has the SAME charge-anim + display CODE** — so the difference is NOT missing code, it's the **board CONFIG/DTB baked in** (RG52-mini vs RG43V). The EmuELEC one's config matches the RG43V → charges; the RG52 one doesn't.
- **Both are SIGNED FITs (`sha256,rsa2048`)** → CANNOT modify the u-boot binary (no key). BUT the boot logo is a **swappable resource**, and our Ragnarök splash isn't baked into u-boot anyway — it's drawn by the **`ragnarok-splash` program** (`packages/tools/ragnarok-splash/sources/main.c`, raster blitter) onto the framebuffer u-boot sets up + the `ragnarok-boot-progress.service`. So "EmuELEC u-boot killed the splash" (7/28) = its logo/framebuffer handoff differs, NOT that our splash is inside u-boot. Fix path = flash the full EmuELEC kit (2-piece: MiniLoaderAll.bin loader + ba36895 uboot TOGETHER) + swap the logo resource / verify the drm-logo handoff so ragnarok-splash has a framebuffer.
- ⛔ **BLOCKED: cannot flash/test on a DEAD battery** (7/31 Cole drained it to 0 testing). MASKROM flash of the one unrecoverable-by-card chip MUST be done on a live, charged device with the revert kit (`rocknix-uboot-REVERT.img`) staged. Charge first, then flash+test charge-while-off + splash live.

See [[ragnarok-uboot-charge-plan]], [[ragnarok-device-ssh]], [[ragnarok-crlf-boot-bug]], [[ragnarok-dtb-pass-tested-targets]].
