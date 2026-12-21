---
name: ragnarok-calibrator-research-done
description: "8/9: ALL 12 Auto Display Calibrator research questions SOLVED (Cole: research it myself, don't hand him homework, don't stop till everything's answered). Full verified answers in E:\\Files\\Ragnarok-Auto-Display-Calibrator-RESEARCH-ANSWERS.md. Key: hook=runemu.sh; RA override=--appendconfig /tmp/.retroarch.cfg; aspect index 8:7=15, Square=21, Core=22, 4:3=0; refresh already wired (display_mode+set_refresh_rate+wlr-randr); shaders that pass on Mali-G52=zfast-crt/sharp-bilinear/crt-pi (xBRZ/royale FAIL); texture packs = PS1/PSP/DC/N64 only, NOT 2D systems; toggle=AUTO-detect TV, no manual switch."
metadata: 
  node_type: memory
  type: project
  originSessionId: 336afd17-c52b-4278-9bb1-5db00b81b5b0
  modified: 2026-08-09T11:39:14.657Z
---

# Auto Display Calibrator — RESEARCH COMPLETE (8/9)

**Cole's directive:** research all of it MYSELF (tools: his tree first, then WebSearch/Google Pro/Context7/MS Learn) — don't hand him copy-paste homework, and don't keep stopping to checkpoint; solve every question and any it spawns. DONE. Full verified doc: **`E:\Files\Ragnarok-Auto-Display-Calibrator-RESEARCH-ANSWERS.md`**.

## The build recipe that fell out of the research (all source/doc-verified)
- **Universal hook** = `packages/rocknix/sources/scripts/runemu.sh` (wraps cores AND standalones). Args `$1`=ROM, `-P`=platform, `--core=`, `--emulator=`; has `get_setting` + `performance`.
- **RetroArch per-system** = write to `/tmp/.retroarch.cfg` (runemu passes `--appendconfig`). Aspect index (from HIS RA source): **0=4:3, 7=3:2, 15=8:7, 21=Square pixel, 22=Core provided, 23=Custom** + `video_scale_integer`.
- **Standalone keys:** DuckStation `settings.ini` `[GPU]ResolutionScale`+`[Display]AspectRatio`/`CropMode`/`Stretch`; Flycast `emu.cfg` `rend.Resolution`/`rend.WideScreen`/`rend.CustomTextures`; PPSSPP `ppsspp.ini` `[Graphics]InternalResolution`/`ReplaceTextures`; Mupen `[Video-GLideN64]AspectRatio`/`UseNativeResolutionFactor`/`txHiresEnable`. (PPSSPP+Mupen cfgs generate on first run.)
- **Refresh/judder (already wired):** runemu `display_mode`→`set_refresh_rate` via `wlr-randr`, restores on exit. RK628=HDMI 1.4 → NO hardware VRR; use exact-refresh + RA "sync to exact content framerate."
- **Shaders that PASS on Mali-G52:** zfast-crt, sharp-bilinear, crt-pi. FAIL: xBRZ, Super-xBR, ScaleFX, crt-royale, crt-guest. 2D→light shader; heavy 3D→no shader.
- **AI texture packs (offline):** PS1(DuckStation VRAM Write Replacement), PSP(`PSP/TEXTURES/<GAMEID>/`), DC(Flycast CustomTextures), N64(GLideN64 `txHiresEnable`, flakiest on ARM). 1GB → 2x not 4x, avoid Preload. **NES/SNES/GEN/GB/GBA CANNOT** (2D, no textures).
- **Toggle:** AUTO-detect TV via wlr-randr HDMI-connected (Cole killed the manual switch). content-type=GAME flag already auto.
- **Native-spec table (Q1):** in the E:\Files doc.

## Status
Research = DONE. Build = NOT started (gated on Cole's word). The one thing already baked: HDMI content-type=GAME kernel patch [[ragnarok-hdmi-out-rk628-and-content-type]]. Next when he says go: wire the calibrator into runemu (write appendconfig + display_mode + shader per system, auto on TV-detect). [[ragnarok-everything-universal]] [[bentaco-no-redundant-duplicates]]
