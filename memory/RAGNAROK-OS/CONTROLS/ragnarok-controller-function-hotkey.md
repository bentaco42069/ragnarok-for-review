---
name: ragnarok-controller-function-hotkey
description: "Cole's FUNCTION-button hotkey scheme for controllers (PC done by him, handheld to build): bind the Function button as RetroArch hotkey-enable so every hotkey is Function+button; auto-apply on controller connect (BOTH PC+handheld) via the auto-calibrator, with an off-switch. Quit STAYS Select+Start."
metadata: 
  node_type: memory
  type: project
  originSessionId: 5880311e-63d6-4c87-be77-dc8fa41cb701
  modified: 2026-08-12T11:06:29.434Z
---

# 🎮🔘 CONTROLLER FUNCTION-BUTTON HOTKEYS + AUTO-CALIBRATE-ON-CONNECT (Cole 8/12)

## WHAT COLE WANTS (his words, decoded)
His DualSense **PS button** was empty on the PC, so **he** set it as RetroArch's **hotkey-enable ("Function") button**. Now every hotkey is **Function + button** (no double-press). He LOVES it and wants the **handheld** set up the exact same way. This is a **NEW feature for the handheld** — it never had a function button; he had no problem without it, he just likes it now from the PC. **For BOTH platforms**, baked so **every install** has it. Ties into [[ragnarok-auto-calibrator]] and [[ragnarok-bt-controller-persistent-mapping]].
⛔ **DO NOT touch the PC** — it's already how he wants it. I only READ the PC to mirror it onto the handheld.

## PC SCHEME = THE MIRROR TARGET (decoded from `C:\RetroBat\emulators\retroarch\retroarch.cfg`)
enable_hotkey = btn **5** (PS/Guide = FUNCTION). Player1 map: 0=B 1=A 2=Y 3=X 4=Select 6=Start 7=L3 8=R3 9=L1 10=R1 11=Up 12=Down 13=Left 14=Right. Hotkeys:
- **FN+X** (3) = RetroArch menu · **FN+A** (1) = pause · **FN+B** (0) = mute
- **FN+Up** (11) = save state · **FN+Down** (12) = load state · **FN+Left/Right** (13/14) = slot −/+
- **FN+L1** (9) = rewind · **FN+R1** (10) = fast-forward (hold_fast_forward + toggle_fast_forward both =10)
- exit_emulator = nul on PC.

## ⛔ HARD CONSTRAINT (Cole, emphatic): QUIT STAYS SELECT+START
"The only thing I don't want function is the quit. I absolutely love the double-press Select+Start." → Function drives EVERYTHING EXCEPT quit. Keep **Select+Start = quit**, untouched. Since RetroArch has only ONE `input_enable_hotkey_btn`, moving enable to Function would break the current Select(enable)+Start(exit) quit — so preserve quit via **`input_quit_gamepad_combo`** (independent of enable_hotkey; RetroArch checks it separately). Need exact enum for Start+Select (likely INPUT_TOGGLE_START_SELECT = **4** — ⚠️ NOT yet verified; RetroArch source isn't in the build tree, downloaded at build; ROCKNIX default quit_combo=0). `input_menu_toggle_gamepad_combo` exists too.

## HANDHELD FACTS (RG43V) — verified from build tree, NOT guessed
- Gamepad cfg: `projects/ROCKNIX/packages/emulators/libretro/retroarch/retroarch-joypads/gamepads/rk3562-joystick.cfg` (input_device="rk3562-joystick").
- **Current** (default, NO function button): enable_hotkey=**8**(Select), exit=**9**(Start) → Select+Start quit; menu=2(X), fps=3(Y), load=13(Up), save=14(Down), slot+=16(Right), slot−=15(Left), rewind=4(L2), fast-forward=5(R2).
- Button map: 0=B 1=A 2=X 3=Y 4=L2 5=R2 8=Select 9=Start 11=L3 12=R3 13=Up 14=Down 15=Left 16=Right. **⚠️ L1/R1 are AXES, not buttons** (`input_l_axis="+2"`, `input_r_axis="+5"`) — so mirror FN+L1 rewind / FN+R1 fast-forward using the axes, not button numbers.
- **FUNCTION button = BTN_MODE (keycode 316).** Real hardware button (ADC key), routed into the joypad by patch `packages/linux/patches/mainline/0004-input-adc-keys-redirect-keycode-316-to-rocknix-joypa.patch` (ADC key 316 → `input_report_key(joypad, BTN_MODE, …)`). It exists but was never mapped to anything.
- ⚠️ **BTN_MODE's RetroArch button INDEX on rk3562-joystick = STILL TO PIN DOWN** — varies per device (other rocknix pads: most enable_hotkey=8/Select, H700=10, XU10=16 → NOT guessable). Get it from the rocknix-joypad driver's button array OR live `evtest`/`sdl2-jstest` on .54.

## PLAN TO BUILD (both, baked)
1. Handheld built-in pad: set `rk3562-joystick.cfg` → enable_hotkey=BTN_MODE index; FN+combos mapped to RG43V buttons (menu=X2, pause=A1, mute=B0, save=Up13, load=Down14, slot−=Left15, slot+=Right16, rewind=L1 axis, fast-forward=R1 axis); ADD `input_quit_gamepad_combo`=Start+Select so quit stays Select+Start. Bake in build source (survives clean flash).
2. **Auto-calibrate-on-connect (Cole's final design, part of the calibrator):** when ANY controller connects (handheld OR PC): FIRST time → auto-write button map + FN hotkey scheme, tell them. Toggle **"Re-check controller on every connect" — ON by default**: ON → each reconnect rechecks + ASKS before recalibrating (keeps non-tinkerers correct); **OFF → frozen after first calibration, their custom button changes stick forever, never auto-reverted** (the protect-my-settings guarantee). Remember pad by ID. Freedom-not-lockdown [[ragnarok-philosophy-freedom-not-lockdown]], accessibility mission.

## 📤 UPSTREAM STRATEGY (Cole 8/12 — agreed)
Real update-safety = keep ALL changes as clean PATCHES (the patcher discipline [[bake-and-save]]) + PIN versions / update on his schedule (an upstream release can't break an OS he didn't update). Upstream (ROCKNIX/RetroArch) will NOT accept his branded/personal stuff (theme/Odin/Thor/runic/art/hotkeys) — don't rely on that. Optionally send **ONLY the generic hardware fixes** to ROCKNIX so they carry them = less for him to re-apply: **RG43V support, VRR/FreeSync-over-HDMI, charging fix, and the Bluetooth (BT+charge DTB / HUSB311 / rk915 BT-dongle) fix**. ⛔ Prep as a clean set for HIS review; NEVER send/submit anything without his explicit GO (external publish action).
