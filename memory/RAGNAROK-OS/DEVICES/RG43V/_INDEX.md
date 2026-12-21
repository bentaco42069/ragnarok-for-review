# RAGNAROK-OS/DEVICES/RG43V

## Sub-folders
- 📁 **[BOOT](BOOT/_INDEX.md)**
- 📁 **[CONTROLS](CONTROLS/_INDEX.md)**
- 📁 **[HARDWARE-POWER](HARDWARE-POWER/_INDEX.md)**
- 📁 **[THEME](THEME/_INDEX.md)**

## Files (6)
- **[ragnarok-rg43v-functional-state.md](ragnarok-rg43v-functional-state.md)** — Hardware/functional truth of the RG43V after the first real flash (boot, charging, BT, boot-speed, module-resync) — from live SSH debugging 2026-07-27
- **[ragnarok-rg43v-husb311-DONE.md](ragnarok-rg43v-husb311-DONE.md)** — ✅ 8/6 THE BT+CHARGE DTB FIX IS DONE + COMPILE-PROVEN. HUSB311 Type-C block ported from the RG52 Mini into rk3562-rg43v.dts (covers BOTH RG43V wifi var
- **[rg43v-charging-diagnosis.md](rg43v-charging-diagnosis.md)** — RG43V battery %/charge diagnosis — gauge is WRONG (sample_res in battery not charger node); OS lives on eMMC not card
- **[rg43v-controls-fix.md](rg43v-controls-fix.md)** — RG43V (rk3562-joystick) button map + the deployed RetroArch controls/hotkey/trigger fix, and the /storage-full gotcha
- **[rg43v-ddr-speed.md](rg43v-ddr-speed.md)** — RG43V RAM ran 1840 while DTB claimed 3120 â€” the blob wins. Retune to 1560 baked in 7/16; 3120 BLACK-SCREENS â€” the 1560 blob was 1392+freq only; no
- **[rg43v-overclock.md](rg43v-overclock.md)** — RG43V overclock TRUE CEILINGS (7/20 re-derived). Every 'ceiling' in the old body below was BEATEN: CPU 2016â†’2496 (our armclk patch), GPU 1000â†’1100
