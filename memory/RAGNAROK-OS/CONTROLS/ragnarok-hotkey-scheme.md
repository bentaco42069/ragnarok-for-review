---
name: ragnarok-hotkey-scheme
description: "The COMPLETE Ragnarok hotkey scheme (built in input_sense) — universal combos that work in EVERY emulator incl. standalones: Select+Start x2=exit, Select+A=pause, +screenshot/perfmode/gameguide/mangohud/screen-switch/brightness/LED/wifi/volume. Plus RetroArch in-game binds. What's still missing: per-emulator tuned settings + A/B swap."
metadata:
  node_type: memory
  type: project
  originSessionId: d088c381-eb9b-4c0c-a74f-e6c66a264f51
  modified: 2026-08-07T17:47:32.872Z
---

# 🎮 THE COMPLETE HOTKEY SCHEME — don't ever say it's incomplete without checking this

## ⚡ 8/7: COLE'S FINALIZED HOTKEY REDESIGN (decided live) + the CRAZY TAXI / every-emulator GAP
**🔴 REQUIREMENT (emphatic, the big one):** hotkeys must work in **EVERY emulator, EVERY core, EVERY system** that can take them — NOT just RetroArch. Cole launched **Crazy Taxi (Flycast / Dreamcast standalone)** and **his hotkeys were NOT there** = a REAL, confirmed gap. Standalones don't read `retroarch.cfg`; they get hotkeys from **input_sense universal combos + their own `.gptk`/gptokeyb keymaps**. Must AUDIT + wire EVERY standalone (flycast, ppsspp, drastic, yabasanshiro, etc.), not assume RetroArch coverage = done.

**🔬 ROOT CAUSE CONFIRMED 8/7 (enumerated ALL standalones FROM THE SYSTEM, not memory):** standalones get hotkeys from **gptokeyb `.gptk` keymaps**, where `button_hk = <key>` = what that button sends while the hotkey modifier (SELECT) is held. **Crazy Taxi = `flycast2022-sa/config/flycast.gptk` has its `_hk` binds BLANK (`\\`)** except l1/r1/r2 → that is EXACTLY why no hotkeys. DraStic's `.gptk` is FULL (a_hk/b_hk/x_hk/y_hk/l1_hk/l2_hk/r1_hk/r2_hk all mapped) → works. **FIX = populate each standalone's `.gptk` `_hk` binds with THAT emulator's OWN save/load/menu/ff/screenshot keyboard shortcuts — per-emulator, CANNOT copy one emu's keys to another; research each emu's real keys (no guessing).**
- **The 40 standalones on the system:** aethersx2, amiberry, azahar, bigpemu, cemu, cpymo, daedalusx64, dolphin, drastic, drastic_adv, duckstation, eka2l1, flycast, flycast2022, free-j2me, gzdoom, hatari, hypseus-singe, mednafen, melonds, minivmac, mrp, mupen64plus, nanoboyadvance, onscripter, openbor, openbor-ff, pico-8, ppsspp, ppsspp2021, rpcs3, ruffle, scummvm, skyemu, supermodel, vice, vita3k, xemu, yabasanshiro.
- **Ship a `.gptk` (12):** flycast, flycast2022, drastic, azahar, melonds, eka2l1, ruffle, cpymo, mrp, free-j2me, skyemu (+ ppsspp via `sources/RK356X`). The REST use native controller input or other keymaps → audit each individually.
- **Method:** for each, look up the emulator's real keyboard shortcuts, fill the `_hk` binds to Cole's scheme, bake in source, device-verify Sunday. This is the #1 open CONTROLS item.

**🔧 ARCHITECTURE FINDING 8/7 (the REAL constraint — verified on Flycast, don't relearn this):**
- BOTH RetroArch (`input_enable_hotkey` = ONE button = SELECT) AND gptokeyb standalones (`_hk` = ONE hotkey modifier = SELECT) natively support **only ONE modifier**. Cole's scheme uses **FOUR** (SELECT / START / L1 / FN). One config file can't express four modifiers.
- Each standalone only exposes the internals IT supports via keyboard. **Flycast `config/SDL_Keyboard.cfg` has ONLY 3 actions:** `9:btn_fforward`(SDL scancode 9=key **f**), `15:btn_jump_state`=LOAD(scancode 15=key **l**), `22:btn_quick_save`=SAVE(scancode 22=key **s**). **No rewind, no slots, no screenshot key** (menu = the controller `btn_menu`; everything else must come from input_sense). So Flycast ALREADY had SELECT+L1=load, SELECT+R1=save, SELECT+R2=ff (`l1_hk=l r1_hk=s r2_hk=f`) — just NOT Cole's layout, and it physically can't do rewind/slots.
- **CONCLUSION (the correct architecture):** true "identical hotkeys in EVERY emulator" cannot come from patching 40 one-modifier configs with different capabilities. Route the multi-modifier scheme through the **input_sense daemon** (already universal via the PID trick) — it injects the correct key into whatever emulator is running. Map each emulator's supported internals as close to his scheme as that emulator allows; OS-level combos stay universal via the daemon. **MUST be device-verified — it injects keystrokes into live emulators, timing is testable only on hardware (Sunday).**

**⚠️ CORRECTION 8/7 (after Cole said "look at what the PC art-scraper instance just did" — it worked on every system): NO NEW PROGRAM NEEDED. My "must build a daemon" take was overcomplicated.** The RetroBat PC set the whole scheme in ONE `retroarch.cfg` and every RetroArch system took it, because **RetroArch NATIVELY has each function as its own bind, all under one `enable_hotkey` + a 2nd button:** `input_hold_fast_forward` AND `input_toggle_fast_forward` (SEPARATE binds — so his hold/toggle split IS native), `input_rewind`, `input_ai_service` (= the Live Translator, on a btn), `input_cheat_toggle`/`cheat_index_+/-`, `input_save_state`/`load_state`/`state_slot_±`/`screenshot`/`menu_toggle`/`exit_emulator`. The handheld's `retroarch.cfg` ALREADY carries this → **most of his library is already covered.** input_sense already does the OS-level universal combos (exit/pause/screenshot/perf/brightness/volume). **So the ONLY real gap = the STANDALONES' `.gptk` keymaps** (flycast/ppsspp/drastic/etc.) — per-emulator CONFIG EDITS within each emu's own capabilities (Flycast = only save/load/ff). Ref working scheme: `/c/RetroBat/emulators/retroarch/retroarch.cfg`.

**THE FINALIZED SCHEME (Cole 8/7 — these are DECISIONS; build edits below still need making+verifying):**
- **SELECT + START ×2** → Exit · **SELECT + A** → Pause · **SELECT + X** → Menu
- **SELECT + L1** → Rewind · **SELECT + R1** → **HOLD** fast-forward · **SELECT + R3** → Netplay (host/join)
- **START + D-pad** → Up=Load, Down=Save, Left/Right=slots  *(MOVE off SELECT+D-pad → START+D-pad; also unloads the overloaded SELECT)*
- **L1 + A** → Screenshot · **L1 + B** → Perf mode (**ALL 5 tiers**) · **L1 + X** → Game Guides · **L1 + Y** → FPS overlay
- **FN + Up/Down** → Brightness · **FN + A** → **TOGGLE** fast-forward · **FN + B** → Mute · **FN + X** → Babel Fish (translate+TTS, toggle, TO BUILD) · **FN + Y** → Cheats on/off · **FN + Touch** → Keyboard
- **(no mod) Up/Down** → Volume · **Hold SELECT on a game (ES)** → that game's options menu
- **REMOVED (he does NOT want):** disk prev/next, duplicate screenshot (SELECT+R3 freed→netplay), WiFi on/off, LED/power-off.
- **OPEN/unused:** SELECT+L2, SELECT+R2, FN+Left, FN+Right.

**Perf "only cycles 2" ROOT CAUSE (found 8/7):** `ragnarok-perfmode toggle` DOES cycle all 5, BUT thor(75)/surtalogi(100) are gated behind the Ride-of-Valkyries consent flag → without it, toggle only does Valhalla↔VikingRage = **2**. Cole heatsinked everything → wants all 5. Fix: auto-set the consent flag (he's cooled) or ungate the ladder.

**CONFLICT found (8/7 audit):** SELECT is the hotkey modifier in BOTH `retroarch.cfg` (`input_enable_hotkey_btn=8`) AND `input_sense` (`BTN_HOTKEY_B=BTN_SELECT`) → SELECT badly overloaded; **SELECT+START exits on a SINGLE press in RetroArch cores** (defeats his press-twice safety). Moving load/save/slots to START+D-pad is part of the unload.

**⚠️ STATE = DECIDED + SAVED, NOT YET BAKED.** Real edits still owed: `retroarch.cfg` + `rk3562-joystick.cfg` (move load/save/slots to START, split FF, add netplay/mute/cheats/babelfish, remove disk) + `input_sense` (FN layer redesign, perf all-5) + **every standalone `.gptk`** so Crazy Taxi etc. actually get them. Full list also saved: `E:\Files\Ragnarok-hotkeys-FINAL.md`.

## ⚡ 8/2: DEVICE DRIFT + DOUBLE-FIRE FIX + Cole's desired refinements
Cole hit **Select+B = slow-down AND fast-forward at once** (he was RIGHT — I kept mishearing "slow" as rewind; it was `input_toggle_slowmotion`). The DEVICE's `/storage/.config/retroarch/retroarch.cfg` had DRIFTED from source: slowmotion=0(B) + toggle_fast_forward=0(B) + screenshot=0(B), rewind=11(L3), load=5(R1), save=4(L1). FIXED live 8/2 to match source: `rewind=4(L1)`, `toggle_fast_forward=5(R1)`, `slowmotion=nul`, `hold_fast_forward=nul`, `screenshot=nul`, `load=13`(dpad↑) `save=14`(dpad↓) `slots=15/16`(dpad←→), enable_hotkey=8(Select), exit=9(Start), menu=2(X), pause=1(A). B now fully clean. (Source RK356X retroarch.cfg already had these — flash-safe. Backup at `.pre-hkfix`.)

**Cole's REMAINING desired refinements (NOT done yet — Phase 2, needs input_sense edits):**
- **Load/Save/Slots → START + D-pad** (up=load, down=save, left/right=slots), NOT Select+D-pad ("easier than holding select"). RetroArch has ONE hotkey-enable (Select), so route Start+D-pad via input_sense (universal, works all emulators).
- **Perf-mode CYCLE → Select + L3**, stepping ALL FIVE 0→25→50→75→100 in order (currently L1+South=B just flips Valhalla↔Valkyries via `ragnarok-perfmode toggle`; make it cycle all 5).
- **Frame-rate/FPS → Select + Y** (was L1+Y MangoHud; Select+Y is free now that AI-translate is unhooked).
- **FN modifier is DEAD on device** — supposed to be brightness(FN+↑↓)/LED/WiFi; broken, same input drift.
- Drop the HDMI screen-switch combo (Cole has no HDMI).
- LEAVE ALONE: Select+Start×2=exit (Cole was ANGRY I might touch it — I did NOT), Select+A=pause, L1+A=screenshot, L1+B=perf-toggle, L1+X=game-guides.


Built in **`projects/ROCKNIX/packages/sysutils/system-utils/sources/scripts/input_sense`** (the gamepad daemon) + RetroArch's `retroarch.cfg`. He asked 7/19 "did we do one or two more?" — YES, I keep under-listing it. Here is ALL of it.

## ✅ VERIFIED AGAINST THE BUILD 2026-07-19 (RetroArch side) — with button-ID decoder
**rk3562 SDL IDs:** 0,1 = the two lower face buttons · 2 = RetroPad **X** · 3 = RetroPad **Y** · 4 = L1 shoulder · 5 = R1 shoulder · 8 = **Select** · 9 = Start · 11/12 = L3/R3 · 13=Up 14=Down 15=Left 16=Right. **A/B swap:** `input_a_btn=1`, `input_b_btn=0`.
- ✅ hotkey modifier = **Select** (`input_enable_hotkey_btn=8`)
- ✅ **Menu = Select + X** (`input_menu_toggle_btn=2`, and `input_x_btn=2` ⇒ btn2 IS X). **I briefly "fixed" this to 3 and BROKE it — 3 is Y. Reverted. Always resolve the ID through `input_x_btn`/`input_y_btn` before touching it.**
- ✅ **Save state = Select + D-pad DOWN** (14) · ✅ **Load state = Select + D-pad UP** (13) — exactly his 07-04 spec
- ✅ Exit = Select+Start (9); universal double-press handled by input_sense
- ✅ slots = Select+Left/Right · rewind = Select+L1(4) · fast-fwd = Select+R1(5)
- 🟢 **FIXED 7/19: Reset was `input_reset_btn=0`** = a lower face button, right next to the confirm button — that's the "I keep hitting reset by accident" he complained about 07-04. **Set to `nul` in BOTH `sources/RK356X/retroarch.cfg` AND `retroarch-joypads/gamepads/rk3562-joystick.cfg`.**
- 🔴 **TRAP: the per-pad joypad autoconfig (`retroarch-joypads/gamepads/rk3562-joystick.cfg`) carries its OWN hotkey binds (lines ~45-57) and OVERRIDES retroarch.cfg for that pad. Fix BOTH or the change does nothing.**
- 🔬 Triggers: physical L1(4)→RetroPad **L2**, physical R1(5)→RetroPad **R2**, analog axes(+2/+5)→L1/R1. That gives his "L1=brake, R1=gas" in games that read L2/R2. Confirm feel on device.

## Universal combos — work in EVERY emulator (standalones too, via the PID trick)
Modifiers: hotkey-A = `BTN_TL` (L1), hotkey-B = `BTN_SELECT`, hotkey-C = `BTN_START`; FN = `key.function.a/b`.
- **Select + Start ×2** → EXIT any game. `ragnarok_exit_combo` → `/usr/bin/ragnarok-exit-emu`. Two presses (anti-fumble). Name-independent: kills the process tree under runemu's PID (`/tmp/.ragnarok-runemu-pid`), so it escapes Flycast/DraStic/PPSSPP/ScummVM that stock ROCKNIX traps you in (stock does `set_kill stop` before launch = nothing to kill).
- **Select + A** → PAUSE / resume any game. `ragnarok_pause_combo` → `ragnarok-pause-emu` (SIGSTOP tree + mute; wakes it to save on exit).
- **Hotkey(L1) + East** → Screenshot (`ragnarok-screenshot` + "Screenshot Saved" toast).
- **Hotkey(L1) + South** → toggle **Ragnarok performance mode** (Valhalla/Valkyries) `ragnarok-perfmode toggle`.
- **Hotkey(L1) + North** → Game Guides (`game-guides-tool`).
- **Hotkey(L1) + West** → MangoHud FPS/perf overlay (`mangohud_set toggle`).
- **Hotkey(L1) + Back/Record** → Switch screen output HDMI↔handheld (`screen_switch`).
- **FN_A + Touch** → touchscreen keyboard (wvkbd).
- **FN_A + Up/Down** → brightness (+toast). **FN_B + Up/Down** → LED on / poweroff. **FN_A+FN_B + Up/Down** → WiFi enable/disable. **(no FN) Up/Down** → volume.
- Power/lid → `ragnarok-fake-suspend` (screen-off, downloads stay alive — see [[ragnarok-power-suspend-rework]]).

## RetroArch-only in-game binds (retroarch.cfg, RetroArch cores only)
exit(btn9), hold_fast_forward(L), load_state(btn13/f4), menu_toggle(btn2/f1), reset(btn0/h), rewind(btn4/r), save_state(btn14/f2), screenshot(f8), state_slot -/+(btn15/16), toggle_fast_forward(btn5/space).

## 🔴 What's ACTUALLY still missing (the real remaining work, 7/19)
1. **Per-emulator tuned SETTINGS + A/B swap.** DEFINITIVE gap analysis 7/19 (`F:\Claude\work\find_real_gaps.sh` — checks each ES system's DEFAULT core; only standalones that are a system's default AND lack RK356X config are real gaps). Config lives in `standalone/<emu>/config/RK356X/` OR `standalone/<emu>/sources/RK356X/` (check BOTH — ppsspp uses sources/). He said "pre-build now, verify on Ubuntu" (emulation-preflight, not device).
   - **🔴 THE "per-device RK356X folder" HEURISTIC IS MISLEADING — emulators use DIFFERENT config mechanisms.** Only some (flycast, ppsspp, duckstation) use `config/RK356X` or `sources/RK356X`. Others use a device-INDEPENDENT `.gptk` (gptokeyb keymap) or a runtime input-setup script. So "no RK356X folder" ≠ "broken." Verify by reading the package.mk + the actual .gptk/keymap CONTENT.
   - **Actually FINE:** PSP (`ppsspp-sa/sources/RK356X` HAS controls.ini + ppsspp.ini + `.bak-faces` = A/B swap already done; ppsspp2021 borrows it via `../ppsspp-sa/sources/${DEVICE}`). Dreamcast/Naomi/Atomiswave→flycast2022-sa (RK356X ✓). NDS→drastic_adv-sa uses shared **`drastic.gptk`** (no per-chip folder needed). N64→mupen64plus_next, Jaguar→virtualjaguar (libretro). Flycast "no settings last night" = OLD IMAGE.
   - **The one genuine candidate:** Saturn→`yabasanshiro-sa` — only ships a keymap for a different Anbernic pad (`config/devices/keymapv2_rg_arc_joypad.json`); needs an rk3562 keymap OR relies on its runtime `yabasanshiro-input-setup.sh` (the "Reset YabaSanshiro Input" tool). Verify on device.
   - **A/B SWAP — STATE VERIFIED 7/19:** GAMEPLAY swap is DONE across the board — RetroArch joypad `rk3562-joystick.cfg`: `input_a_btn="1"` / `input_b_btn="0"` (RetroPad A←physical B). Flycast (btn0→b, btn1→a) + PPSSPP (.bak-faces) + Saturn model keymap (a←1,b←0) all swapped too.
   - **🔴 MENU swap = `"false"` is CORRECT, DO NOT "fix" it to true.** `menu_swap_ok_cancel_buttons = "false"` gives his intended **B(south)=confirm, A(east)=back** layout. The autostart guard **`packages/rocknix/autostart/002-ragnarok-identity` (section 3)** DELIBERATELY enforces `"false"` on /storage every boot (older backups show `"true"` = the pre-guard state, NOT the target). I wrongly "fixed" it to true 7/19 reading the backups, then reverted — the guard is the authority. Gameplay A/B is separate + correct (joypad input_a_btn=1/input_b_btn=0).
   - **Hotkeys = broadly DONE:** universal combos (input_sense) everywhere; standalones carry their in-game `_hk` hotkeys in their `.gptk` (DraStic has full save/load/menu set); RetroArch full in-game binds.
   - **Genuinely DEVICE-GATED remainder:** Saturn's static keymap needs the pad's hardware GUID → YabaSanshiro auto-generates it at runtime (Reset YabaSanshiro Input tool); confirm the swap survives generation on device. Face-button feel on the pass-through standalones = quick device check, not a rebuild. This is the ceiling of Ubuntu verification for controls.
   - Template/button IDs: flycast `config/RK356X/mappings/SDL_rk3562-joystick.cfg` — A/B SWAP = SDL btn0→btn_b, btn1→btn_a. rk3562 IDs: 0=A,1=B,2=Y,3=X,4=L1,5=R1,8=menu,9=Start,13-16=dpad. See [[rg43v-controls-fix]]. Full verify is device-gated but format/placement verifiable in Ubuntu.
2. **His Flycast trap was likely an OLD image** — the universal exit is in the current build tree; needs delivery + boot-test to confirm.
3. **Function button reset** (his 7/18 wishlist + 7/19 ask) — FN currently = brightness/LED/wifi. Clarify what "reset" means (restore FN to default, or a FN reset combo) when tackling.
4. **PC-side auto-config program** (run once on his PC): scan his whole game library, apply community/best-known per-system settings for RK3562 + per-game overrides for tricky titles. "What the internet says" = codified community/libretro consensus, not a live scraper.

Links: [[rg43v-controls-fix]] [[ragnarok-romfolder-button]] [[ragnarok-device-ssh]] [[wsl-no-approval-prompts]] [[apply-fixes-be-proactive]].
