---
name: ragnarok-freesync-vrr-hdmi
description: "8/9: adding AMD FreeSync / VRR over HDMI to the RG43V (RK3562) so it's the FIRST handheld OS with VRR to a TV. Cole's idea, he was RIGHT: the VOP2 display controller HAS VRR in-kernel + the RK628 bridge can send a Vendor-Specific InfoFrame. Signaling patch 0102 WRITTEN + dry-run-applies-clean. NOT proven (needs build+flash + a FreeSync TV). Lives on Thor the Calibrator's picture side. Cole green-lit kernel work."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-10T00:20:04.478Z
  originSessionId: 336afd17-c52b-4278-9bb1-5db00b81b5b0
---

# FreeSync / VRR over HDMI on RG43V (RK3562) — 8/9

Cole's ask (he pushed hard, and he was RIGHT — made me RESEARCH instead of parroting "HDMI 1.4 = no VRR"):
give the handheld **AMD FreeSync / adaptive-sync VRR over HDMI** to a TV, so games look buttery on the
big screen. FreeSync-over-HDMI is a SOFTWARE/signaling capability (not running AMD's Radeon GPU) and
predates HDMI 2.1 — it runs over HDMI 1.4/2.0 at capped res/refresh (his own monitors did it). Goal:
**first handheld OS to run VRR on their handhelds.** Sits on **Thor the Calibrator**'s picture side
[[ragnarok-auto-calibrator]] next to game-mode/ALLM [[ragnarok-hdmi-out-rk628-and-content-type]].

## ✅ FEASIBILITY — CONFIRMED from HIS OWN kernel source (build tree)
- **VOP2 (display controller) HAS VRR:** `enum rockchip_drm_vrr_type` = VFP/HFP/DCLK modes
  (`rockchip_drm_drv.h`); DRM prop **"variable refresh rate"** range 0-144 created + attached to the
  CRTC (`rockchip_drm_vop2.c:11687`), front-porch update path `rockchip_connector_update_vfp_for_vrr`.
  VRR = varying the front porch, the exact FreeSync mechanism. NOT gated out for RK3562.
- **RK628 bridge can send a Vendor-Specific InfoFrame:** `INFOFRAME_VSI`; `rk628_hdmi_config_video_vsi()`
  already builds+uploads a VSIF via `rk628_hdmi_upload_frame()`. That's the FreeSync handshake channel.
- **AMD FreeSync VSIF byte layout** is in the tree (`amd/display/modules/freesync/freesync.c`
  `build_vrr_infopacket_data_v1`): PB1-3 = OUI 0x1A,0x00,0x00; PB6 bit0 Supported/bit1 Enabled/bit2
  Active; PB7 = min Hz; PB8 = max Hz; PB9-10 = FreeSync-HDR(0).

## ✅ BUILT — signaling patch (WRITTEN + dry-run applies CLEAN, NOT compiled/tested)
`projects/ROCKNIX/packages/linux/patches/RK356X/0102-ragnarok-freesync-over-hdmi-vsi.patch` (SOURCE
patch, survives clean build). Adds `rk628_hdmi_config_freesync_vsi()` to `rk628_hdmitx.c` — packs the
AMD FreeSync VSIF (header 0x81/ver1/len8 + checksum + OUI + Supported|Enabled|Active + min=40/max=vfreq)
and writes it to the VSI packet slot with auto-send; called in `rk628_hdmi_setup()` right after the
existing `config_video_vsi`. Generator: `scratchpad/gen_freesync_patch.py`. **`patch -p1 --dry-run` =
clean.** Byte-correct from AMD's own code — not guessed.

## ✅ DRIVING MODEL — VERIFIED from source (greps returned, 8/9 late)
The VOP2's VRR **retime engine is already COMPLETE in-kernel** — the missing work is NOT more kernel
retime code, it's *feeding it a rate*:
- Userspace sets the CRTC prop **"variable refresh rate"** -> `vcstate->request_refresh_rate`
  (`rockchip_drm_vop2.c:10962` set / `:10843` get). When it differs from the mode's vrefresh,
  `vp->refresh_rate_change=true` (`:8598-8606`).
- `vop2_crtc_update_vrr` (`:9896`) validates against **`min_refresh_rate`/`max_refresh_rate`**
  (`rockchip_drm_drv.h:309-310` = the VRR window) then calls **`vop2_crtc_vfp_seamless_switch`**
  (`:9858`) which recomputes vtotal/vfp and `rockchip_connector_update_vfp_for_vrr` (`:9893`).
- So **driving = set that CRTC property to the running game's fps, inside [min,max].** That is a
  **userspace / integration job**, not a kernel gap.
- **Standard connector `vrr_capable` was ABSENT everywhere** (grep: zero hits). The HDMI connector is
  built in `rk628_hdmi_bridge_attach` (`rk628_hdmitx.c:778`). `drm_connector_attach_vrr_capable_property`
  EXISTS + **EXPORTED** (`drm_connector.c:1711`); `min/max_refresh_rate` int fields at drv.h:309-310.

## ✅ PATCH 0103 — connector advertises VRR-capable (WRITTEN + dry-run CLEAN 8/9)
`projects/ROCKNIX/packages/linux/patches/RK356X/0103-ragnarok-vrr-capable-connector.patch` (SOURCE
patch, survives clean build). In `rk628_hdmi_bridge_attach`, right after `drm_connector_attach_encoder`,
adds `drm_connector_attach_vrr_capable_property()` + `drm_connector_set_vrr_capable_property(connector,
true)`. Generator: `scratchpad/gen_0103.py`. **`patch -p1 --dry-run` = CLEAN** (exit 0, no failed hunks,
sibling 0102 present). NOT compiled / not on-device yet. Pairs with 0102 (signaling).

## ⏳ REMAINING (NOT done — do NOT claim it works)
1. **The per-game rate setter (the real 'driving'):** a userspace piece that sets the CRTC "variable
   refresh rate" prop = the game's fps, within [min,max]. Must cooperate with **sway / wlroots (DRM
   master)** — who owns the master + sets the prop is the ON-DEVICE unknown. RetroArch's `sync to exact
   content framerate` is the fps source.
2. **Set the min/max VRR window** — from the TV's EDID monitor-range, or a sane default (e.g. 40-60).
3. **Compile** the kernel with 0102 + 0103 (not yet built).
4. **ON-DEVICE PROOF (needs his RG43V + a FreeSync TV):** build+flash, confirm the TV engages VRR, tune
   the range. First FreeSync-over-HDMI on Rockchip → this pass is where it's real.
⚠️ Build+flash = Cole's GO. Sources: in-tree amdgpu freesync.c + rockchip_drm_vop2.c (all line-cited
above); FreeSync-over-HDMI is HDMI-1.4-capable (his Google Pro answer + AnandTech 2015 demo).
