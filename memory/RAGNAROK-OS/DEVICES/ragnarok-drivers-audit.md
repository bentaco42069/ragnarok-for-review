---
name: ragnarok-drivers-audit
description: "Every device in the RG43V and whether we have the best driver — GPU blob IS the newest (g24p0); the \"missing driver\" list was all my method. Don't redo this."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

# EVERY DEVICE + ITS DRIVER — audited 2026-07-16. Answer: yes, we have the best.

He asked: *"Do we have the best drivers? Every single item that needs a driver, and if not, get them."*

**Method that worked:** the DTB is the truth about what hardware is wired. Take every node with `status="okay"`, get its `compatible`, grep the kernel tree for which `.c` claims it, then check a `.o` exists next to it (built = real). Script: `/home/builder/rag-driver-audit.sh`.

## 🎮 THE GPU — we are on the BEST one. Closed.
Upstream (`github.com/ROCKNIX/libmali`) ships **exactly three** blobs for his **Mali-G52 (bifrost)**: `g2p0`, `g13p0`, **`g24p0`**. We take **g24p0 = the newest**. Nothing better exists.
- variant = `wayland-gbm` (correct — `WINDOWMANAGER="swaywm-env"`), **not** a `nocl` build, so OpenCL is in
- **both** `/usr/lib` (64-bit) and `/usr/lib32` — the 32-bit cores need their own copy
- `libMaliVulkan.so.1` ships
- pinned in `projects/ROCKNIX/packages/graphics/libmali/package.mk` → `DRIVER_VERSION="g24p0"` (the `*)` catch-all covers RK3326/RK3566/RK356X; RK3588 takes g13p0, S922X r51p0)
- **Panfrost is NOT an upgrade here** — the open driver has no Vulkan and no OpenCL for G52. Switching = a downgrade for games. Kernel uses ARM's vendor driver (`CONFIG_MALI_BIFROST=y`), NOT `CONFIG_DRM_PANFROST`.

## Everything else — all present and built
| Device | Driver | Note |
|---|---|---|
| WiFi | `CONFIG_RK915=m` | DTB says `wifi_chip_type="rk915"`; `rk915.ko` + `rk915_fw.bin` both ship |
| Charger / gauge / PMIC | `CHARGER_RK817` + `BATTERY_RK817` + **`MFD_RK808`** | vendor name is RK808, not RK8XX |
| BT | `BT_HCIBTUSB=m` + `BT_HIDP=y` + BCM/RTL | HIDP is the gamepad one |
| USB / hosting | `USB_DWC2` + `USB_DWC3` + `TYPEC` | dr_mode=otg needs these |
| Video decode/encode | all `ROCKCHIP_MPP_*` incl. `mpp_av1dec.o` | Kodi + video |
| Sticks/buttons | `drivers/input/joystick/rk3562-joystick.o` | |
| Audio | rk817 codec via `rockchip_multicodecs` | |
| Display | `DRM_ROCKCHIP` | |

## ⚠️ FALSE "NO DRIVER" HITS — all my method, do not chase again
- **`rockchip,uboot-charge` (charge-animation)** — a **U-BOOT** node. No kernel driver should ever claim it. Correct as-is.
- **`rockchip,drm-logo`** — a reserved-memory region, not a device.
- **`rkvdec`/`rkvenc`** — the compatible has an embedded `\0` (two strings); my grep couldn't match it. **Every MPP decoder IS built.**
- **`syscon`** — matched an unrelated NPCM BMC driver.
- **`wlan-platdata`** — glue node; the real driver is rk915.

## The one genuinely odd thing (needs the device)
DTB enables `rockchip,ram-vendor-storage` but the kernel builds the **MMC**-backed one (`CONFIG_ROCKCHIP_RAM_VENDOR_STORAGE is not set`, `ROCKCHIP_MMC_VENDOR_STORAGE=y`, `sdmmc_vendor_storage.o` built). Vendor storage holds the **MAC/serial**. The working backend is built so this is likely inert. **Tell:** if his router shows a NEW device every boot, the MAC is randomising — then wire the RAM variant. Do not speculatively "fix" it.

All of the above is enforced by [[ragnarok-preflight-script]] sections 0 and 0b — 80 checks, 0 fails.
