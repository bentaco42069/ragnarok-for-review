---
name: ragnarok-boot-presplash-black-fix
description: "8/6 re-verified: the SECONDS of black BEFORE the fire splash = the u-boot layer (no logo) + DDR training + kernel decompress. Needed part = DDR+decompress. Fix = u-boot BMP splashimage (silent boot) + bootdelay=0 + early SPL cache. u-boot changes are risky (a swap black-screened worse before)."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T07:58:38.090Z
---

# 🖤🔌 BOOT-START BLACK (the seconds BEFORE the fire splash) — re-verified 2026-08-06 per Cole
Cole's item: the SECONDS of black at power-on, BEFORE the splash. Some is intentional/needed; he recalled a "rewrite it in the kernel" idea and asked to re-verify precisely. Done, from the record + research.

## Boot chain
BootROM -> **SPL (DDR init/training)** -> **u-boot** -> **kernel decompress + init** -> fire splash (`ragnarok-boot-progress`) -> ES.
- **The pre-splash black = the u-boot layer.** His SD u-boot `8b667457` (RG52-Mini dump) carries NO logo -> screen dark through DDR training + kernel load -> [[ragnarok-boot-logo-blackscreen-rootcause]]. The LATER kernel->ES black is ALREADY fixed (fire logo draws every boot, holds till ES).
- **NEEDED / intentional (can't be zero):** DDR training (SPL loads the DDR-init binary + trains RAM) + kernel decompression. Cole is right that some of it is required.

## THE FIX (cover/reduce the pre-splash black — evidence-backed)
1. **u-boot BMP splash = THE fix for "black before the splash":** set `splashimage` env / `CONFIG_SPLASH_SCREEN` + a BMP -> u-boot paints the fire logo VERY quickly after power-on ("silent boot"), no black during u-boot. It's a config + BMP, NOT a risky u-boot rewrite.
2. **`bootdelay=0` + disable u-boot UART console** -> ~300-800ms saved.
3. **Enable L1/L2 caches as early as possible in SPL** -> single most impactful DDR/SPL speedup.
4. Trim unused kernel drivers -> faster kernel->splash.

## ⚠️ RISK
u-boot changes are dangerous on this unit — a u-boot SWAP black-screened WORSE before -> [[ragnarok-power-charge-broken]]. So test carefully with MASKROM + RKDevTool recovery ready -> [[ragnarok-maskrom-unbrickable-recovery]]. The `splashimage` path is the safest (env/config), not a full u-boot rebuild. Also unexplained: a first-boot black+self-restart, DDR-4266-training suspect -> [[ragnarok-splash-handoff-and-font]].
Sources: RK3566 sub-2s boot guide (industrialmonitordirect); github rockchip-linux/u-boot; rkbin RK3562 DDR init.
