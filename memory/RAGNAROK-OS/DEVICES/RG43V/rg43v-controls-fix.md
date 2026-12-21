---
name: rg43v-controls-fix
description: "RG43V (rk3562-joystick) button map + the deployed RetroArch controls/hotkey/trigger fix, and the /storage-full gotcha"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

**RG43V (AURKNIX/ROCKNIX) controls fixed & deployed 7/12/2026.** Device pad = `rk3562-joystick`, autoconfig lives in `/tmp/joypads/` (tmpfs, `joypad_autoconfig_dir=/tmp/joypads`, regenerated each boot by `control-gen` from read-only `/usr/share/libretro/autoconfig/rk3562-joystick.cfg`). `config_save_on_exit="false"` so retroarch.cfg edits are safe.

**rk3562-joystick raw button IDs:** A=1, B=0, X=2, Y=3, L1=4, R1=5, **L2=axis +2**, **R2=axis +5** (analog!), L3=11, R3=12, Select=8, Start=9, D-Up=13, D-Down=14, D-Left=15, D-Right=16.

**Deployed layout (his archived R40XX layout, mapped to RG43V IDs):** brake→L1, gas→R1 (swap: `input_l_axis=+2`/`input_l2_btn=4`, `input_r_axis=+5`/`input_r2_btn=5`). Hotkeys (hold Select=8): Start=exit (`quit_press_twice=true` → press Select+Start ×2), X=menu (single), D-Down=save state (14), D-Up=load state (13), L1=slot- (4), R1=slot+ (5). `menu_swap_ok_cancel_buttons=true` (B=confirm, A=back). Applied to autoconfig + retroarch.cfg + retroarch32.

**Persistence:** script `/storage/.config/bentaco-controls.sh` + enabled service `/storage/.config/system.d/bentaco-controls.service` (After=tmp-joypads.mount, sleep 6, re-patches /tmp/joypads each boot). Takes effect on next game LAUNCH (RA reads config on content load). Full archived hotkey layout is in the GitHub README fix #8 (`bentaco42069/arkos-r40xx-rk3326-fixes`).

**⚠️ /storage-full gotcha:** RG43V `/storage` = `/dev/mmcblk0p2` is only **1.6G** and was 100% full (blocking config/save writes). Games are on the separate 238G card (`mmcblk1p1` → /storage/games-external + /storage/roms). Cause: stacked swapfiles in `/storage/.cache` (512M `swapfile` + a stray 249M `swap2`). Removed the stray swap2 → 163M free. **Build lesson:** don't over-provision DISK swap on a tiny /storage — lean on zram (already 2GB). See [[custom-os-build-plan]] and [[r40xx-darkos-status]].
