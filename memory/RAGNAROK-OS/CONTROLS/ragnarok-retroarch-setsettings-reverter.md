---
name: ragnarok-retroarch-setsettings-reverter
description: "THE reason RetroArch settings 'never save / keep reverting' on the handheld: setsettings.sh re-stamps retroarch.cfg from system.cfg on EVERY game launch. Fix the ES-side source, not retroarch.cfg."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-29T08:10:27.049Z
---

🟢 **ROOT CAUSE of 'my RetroArch changes never save / the screen keeps going back to small' (solved 2026-07-29, hours of pain):**

`runemu.sh` line ~288 runs **`/usr/bin/setsettings.sh`** on **every game launch**. It reads per-system settings from **`/storage/.config/system/configs/system.cfg`** and SEDs them onto `/storage/.config/retroarch/retroarch.cfg`:
- `set_integerscale()` → `snes.integerscale` writes `video_scale_integer`
- `ratio` → `aspect_ratio_index` (ratio=`core`→index 22, `4/3`→4:3, `8/7`→15)

So editing retroarch.cfg (by hand OR in the RetroArch menu) is **futile** — the next launch overwrites it from `system.cfg`. The trap proved it: retroarch.cfg reverted to `integer=true aspect=15` **while RetroArch wasn't even running** (= a script, not config_save_on_exit).

**The bad values were:** `snes.integerscale=1` (integer scale ON → tiny 768x672 box) + `snes.ratio=8/7` (pillarbox). The build DEFAULT shipped `snes.ratio=8/7` too — the bug's birthplace.

**FIX (both live SD + build source):**
- `system.cfg`: `snes.integerscale=0`, `snes.ratio=core`, `global.ratio=core`.  Build default = `packages/rocknix/config/system/configs/system.cfg`.
- RetroArch keys NOT managed by setsettings (persist fine in retroarch.cfg): `config_save_on_exit="true"` (THIS is why his hotkeys/remaps finally save — it was "false"), `menu_swap_ok_cancel_buttons="true"` (his menu A/B swap), `video_scale_integer_scaling="2"` (smart). Baked into `packages/emulators/libretro/retroarch/sources/RK356X/retroarch.cfg` (RK356X = the RG43V's SoC dir).

⚠️ **He NEVER touched his controls — I did NOT swap A/B.** When config reverted to an old state it took the old A/B menu-swap with it, which LOOKED like I changed buttons. Be explicit about that; he got very angry twice thinking I remapped his keys. His confirmed-good setup: **core provided aspect, integer scaling OFF, smart scaling, menu A/B swap ON, hotkeys save.**

**LESSON: on ROCKNIX, per-system emulator video settings live in `system.cfg`, applied by setsettings.sh at launch — fix THERE, never in retroarch.cfg alone.** To capture what he set in the RetroArch menu: read his retroarch.cfg values, map the aspect index back to a ratio string, write it into system.cfg.

[[ragnarok-boot-and-retroarch-fixes]] [[ragnarok-auto-calibrator]] [[NEVER-GUESS-verify-or-dont]]
