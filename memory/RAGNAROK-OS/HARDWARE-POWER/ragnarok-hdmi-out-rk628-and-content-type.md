---
name: ragnarok-hdmi-out-rk628-and-content-type
description: "8/9 kernel/DTB dig (Cole pushed for it): the RG43x/Mini boards DO have HDMI video-out — via an RK628 bridge chip (SoC parallel RGB666 -> RK628 -> HDMI), active at boot. HDMI 1.4 class (1080p60 max, NO VRR, NO ALLM — those are HDMI 2.1). rk628_hdmitx.c already sends the AVI InfoFrame but left content-type unset. CREATED patch 0101 (itc=true, content_type=GAME) so a TV auto-engages Game Mode (low lag + keeps its upscaler). OS 'GameMode' baked earlier = FeralInteractive perf daemon, NOTHING to do with TV game mode. AUDIT GAP Cole caught: HDMI/display-output-bridge layer was never audited."
metadata: 
  node_type: memory
  type: project
  originSessionId: 336afd17-c52b-4278-9bb1-5db00b81b5b0
  modified: 2026-08-13T23:52:28.804Z
---

# HDMI-OUT via RK628 + content-type=GAME patch (verified 8/9)

**Cole pushed to get into the kernel/DTB for the TV-upscaling idea — and it exposed a whole capability layer the audit never touched. He was right, and he called it: this is exactly why he didn't want to build before a real kernel/DTB dig.**

## Video-out: EXISTS (verified in DTB + driver)
- `devices/RK356X/linux/dts/rockchip/rk3562-darkos.dtsi`: `rk628-hdmi-out`, `rgb_out_hdmi` -> `rgb_in_hdmi`. Path = RK3562 VOP -> parallel **RGB666** -> **RK628 bridge chip** -> HDMI to TV.
- ACTIVE at boot (the rk628 bridge probes; it was the source of the `hdmi-audio-codec ... i2s-hifi: -19` boot spam we silenced — HDMI **video** stayed on). rg43v-v1.dts comment confirms "HDMI VIDEO" kept.
- **Class = HDMI 1.4** (RK628 TX): ~1080p60 max, **NO VRR, NO ALLM** (those are HDMI 2.1). So RetroArch's VRR toggle has no VRR link over this HDMI. TV upscaling still works (feed 1080p, TV scales to its panel); Game Mode triggered by content-type (patch below) or manually; judder handled by software frame-pacing, not hardware VRR.
- Ties to his existing `Stilla Sjónvarp (TV Calibrate).sh` — same HDMI-out path.
- **✅ Cole CONFIRMED 8/9 (his hardware = authoritative): the handheld HAS a physical mini-HDMI → HDMI port.** ("yes asshole it does, I wouldn't have told you it did if it didn't.") Resolves the old "no HDMI" note — that was about his desk/PC setup, NOT the device. The RK628 bridge is the controller behind that mini-HDMI jack. Do NOT re-litigate. [[bentaco-dont-relitigate]]

## The content-type=GAME patch (CREATED + dry-run verified, NOT yet built)
- `drivers/misc/rk628/rk628_hdmitx.c` fn `rk628_hdmi_config_video_avi()` builds+uploads the AVI InfoFrame (`drm_hdmi_avi_infoframe_from_display_mode`, `INFOFRAME_AVI`) but left `itc`/`content_type` UNSET -> TV never told "this is a game."
- RK628 = **drivers/misc** driver (NOT a DRM connector) -> content-type CANNOT be set from userspace via a DRM property. Must patch the driver. (This is exactly why the kernel dig was needed.)
- CREATED: `packages/linux/patches/RK356X/0101-ragnarok-hdmi-avi-content-type-game.patch` — adds `frame.avi.itc = true; frame.avi.content_type = HDMI_CONTENT_TYPE_GAME;`. Baked in source (survives flash), next to `0100-ragnarok-kernel-cpu-armclk-2496.patch`.
- **VERIFIED:** `patch -p1 --dry-run` applies clean; `include/linux/hdmi.h` has the fields (`itc`, `content_type`, `HDMI_CONTENT_TYPE_GAME`). **NOT yet verified:** compiles (needs kernel build) + TV behavior (needs flash + TV). Both gated on Cole's go.
- **SOUND (kernel source cross-checked 8/9):** patch is on the LIVE path — `config_video_avi` (line 550) <- `rk628_hdmi_setup` (521) <- `rk628_hdmi_bridge_enable` = the DRM bridge `.enable` callback (line 819) = fires on every HDMI bring-up. `drivers/video/hdmi.c` pack: `if (frame->itc)` sets ITC bit (line 159); `content_type` packed into CN bits 5:4 (line 165); GAME = enum 3 = CN `0b11` (CEA-861). The bits reach the wire correctly.
- **UNIVERSAL BY CONSTRUCTION (Cole 8/9 emphasized "every system, cores AND standalones"):** the flag lives in the HDMI driver BELOW the app layer -> EVERY output over HDMI inherits it: RetroArch cores AND standalones (PPSSPP/Flycast/DuckStation/DraStic/Mupen64), Kodi, ES menu. One patch, every system — no per-emulator work. ⚠️ The OTHER calibrator half (per-system NATIVE res/aspect/scaling) is NOT automatic — needs the universal launch hook per emulator. [[ragnarok-everything-universal]]
- Alt value = `HDMI_CONTENT_TYPE_GRAPHICS` (PC/graphics = sharpest, least processing) — candidate to wire to the Auto Display Calibrator toggle later per [[ragnarok-philosophy-freedom-not-lockdown]].

## GameMode clarification (verified — do NOT conflate again)
- The OS "GameMode" baked earlier = **FeralInteractive GameMode** (`packages/oem/rocknix-meta` depends `gamemode`; dbus `com.feralinteractive.GameMode`; `desiredgov=performance`; helpers cpugovctl/gpuclockctl). It is a **CPU/GPU performance daemon** for the handheld's own chips. It does NOT touch HDMI, does NOT signal the TV, is unrelated to the TV's Game Mode. [[ragnarok-gamemode-baked]]

## ⚠️ UNVERIFIED COMBO (Cole caught it 8/13): HDMI-out + OTG(BT+charge) ALL THREE at once = the TV-stick use case
We proved OTG BT+charge together [[ragnarok-rg43v-husb311-done]], and HDMI-out works — but NEVER all three simultaneously. **Good news by topology = SEPARATE PORTS:** HDMI = the mini-HDMI jack via the RK628 bridge (SoC RGB666→RK628); charge+BT = the USB-C port via HUSB311. Plugging into HDMI does NOT touch the USB-C → it shouldn't break OTG charge+BT electrically. **The real flash-test question = POWER BUDGET:** charge-while-hosting-a-BT-dongle is already proven, but WITHOUT the added HDMI + TV-res-game draw — so does incoming charge KEEP UP under full TV load, or just slow the drain? Also confirm no DTB regulator/clock overlap when both the RK628 stack + USB-C stack are active (low risk, never exercised together). → **on-device flash-test checklist** (V Pro / Mini cards), gated on his GO. This is the TV-stick / 3-in-1 core use case [[ragnarok-multidevice-plan]] [[ragnarok-0804-power-drain-measured]].

## AUDIT GAP (add to the full audit)
The **HDMI / display-output bridge (RK628)** subsystem was never in the audit — the kernel display drivers were never opened. New audit category: HDMI-out path, RK628 driver (TX video/audio, CEC on the RX side), InfoFrames, panel/display modes. [[audit-means-full-audit]] [[ragnarok-SUNDAY-full-system-audit-MANDATE]] [[research-not-speculate]]
