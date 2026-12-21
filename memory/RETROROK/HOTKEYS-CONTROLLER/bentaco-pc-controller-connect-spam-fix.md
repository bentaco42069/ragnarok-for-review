---
name: bentaco-pc-controller-connect-spam-fix
description: "8/14 PC RETROROK: the 'DualSense Wireless Controller connected' NOTIFICATION SPAM in EmulationStation (floods the screen, accelerates, then stops and the pad works). ROOT CAUSE = ES's own SDL input code re-initing the joystick subsystem on hotplug = a feedback loop. NOT hardware/Bluetooth, NOT the scraper work. FIXED + rebuilt + deployed."
metadata: 
  node_type: memory
  type: project
  originSessionId: 91b8ceaa-b0f9-43cf-8c4d-c7477e4770b1
  modified: 2026-08-14T15:09:50.715Z
---

# 🎮🔁 8/14 DualSense "connected" notification-spam in ES — root cause + FIX

**Symptom (Cole, live):** ES floods with "DualSense Wireless Controller connected" popups stacking down the screen; the spam SPEEDS UP, then abruptly STOPS and the controller starts working. Recurring; he blamed my session's changes.

**NOT the cause (proven with data, before touching anything):**
- USB selective suspend on the ACTIVE ("Turbo") power scheme = already **0/Disabled** (AC+DC). Not USB power.
- Windows logged **ZERO** device connect/disconnect events for the DualSense (`Get-WinEvent` System log) — the pad is **stably connected** the whole time. So NOT a Bluetooth/USB hardware flap.
- DualSense connects via BT (`BTHENUM\DEV_A0FA9C3F9FE1`, VID_054C PID_0CE6); BT radio = MediaTek adapter on USB (`USB\VID_13D3&PID_3608`) — a red herring; the flap isn't at the OS level.
- **NOT my scraper work** (that never touched input) and NOT the headless bridge Firefox I'd left running.

**✅ ROOT CAUSE (from the ES source, verified):** `es-core/src/InputManager.cpp` — the `SDL_JOYDEVICEADDED` handler (line ~493) and `SDL_JOYDEVICEREMOVED` (line ~506) call `rebuildAllJoysticks()`, whose signature is `void rebuildAllJoysticks(bool deinit = true)` (`InputManager.h:100`). **Default deinit=true → `SDL_QuitSubSystem(JOYSTICK)` + `SDL_InitSubSystem(JOYSTICK)`.** Re-initing the subsystem makes SDL **re-emit `JOYDEVICEADDED` for every connected pad** → which pops the "connected" notification AND calls `rebuildAllJoysticks()` again = a **self-feeding loop**. It races through SDL's event backlog (accelerating), the queue drains, SDL settles, and it stops (exactly Cole's description). The DualSense over BT exposes several HID interfaces, which kicks it off. The startup path already calls `rebuildAllJoysticks(false)` (no re-init) — the hotplug handlers were the anomaly.

**✅ FIX (done 8/14):** both hotplug handlers → `rebuildAllJoysticks(false)` (rebuild the joystick list WITHOUT re-initing the subsystem — registers the new pad, no re-enumeration, no loop; same safe call startup uses).
- Source edited: `C:\es-build\es-stable\es-core\src\InputManager.cpp` (both `rebuildAllJoysticks();` → `rebuildAllJoysticks(false); // RAGNAROK...`).
- **Patcher (revert-proof):** `C:\es-build\patches\ragnarok-controller-noreinit.py` (idempotent, marker "RAGNAROK: no SDL subsystem re-init on hotplug"). ⚠️ TODO: wire it into the ES build's patch-apply runner + copy to `_Ragnarok-Restore\patches\` so a clean re-clone reproduces it.
- Rebuilt: `cmake --build C:\es-build\es-stable\build --config Release -j16` → exit 0 → `C:\es-build\es-stable\Release\emulationstation.exe`. Verified genuinely new (10-byte diff vs pre-fix binary), still the full custom build (rag-bulk.log marker present).
- **Deployed to all 3 + backups:** live `C:\RetroBat\emulationstation\emulationstation.exe` + guard golden `C:\RetroBat\user\ragnarok\emulationstation-ragnarok-golden.exe` + restore-kit golden `C:\RetroBat\_Ragnarok-Restore\emulationstation.exe` (all 6,551,552 B). Rollback backups = `*.pre-ctrlfix`. All three match so the revert-guard keeps the fix (its check is size-based; old==new size, so I deployed to LIVE directly — didn't rely on the guard).

**PENDING:** Cole relaunch RetroBat → verify the DualSense connects ONCE cleanly (no spam).
**🌐 PORT TO HANDHELD:** the OS ES is the same Batocera fork → **same bug in the OS InputManager.cpp** → port this `deinit=false` fix to the handheld OS build too (fits the PC↔OS port work). [[bentaco-pc-scraper-fix-and-count-0813]] [[bentaco-pc-es-custom-build-deployed]] [[bentaco-retrorok-master-build-plan]]
