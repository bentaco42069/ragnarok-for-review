---
name: ragnarok-restart-plugged-charge-animation
description: "Cole's 7/31 insight (strong, likely ROOT CAUSE): the 'device turns itself ON / restarts when plugged in while OFF' bug = the U-Boot has no charge-screen/battery-animation branch. On RK, plugging a charger into an off unit wakes the SoC and U-Boot runs FIRST; the factory U-Boot shows the battery animation then drops to the red-LED low-power charge state (that animation IS what starts 'charge, don't boot'). A U-Boot missing that branch has no 'stop and charge' path, so it boots the whole OS = the restart. Unifies restart + no-charge-LED + missing-animation."
metadata:
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-31T15:16:16.500Z
---

# 🔌🔋 RESTART-WHEN-PLUGGED-WHILE-OFF = missing U-Boot charge-screen (Cole's 7/31 insight)

**Cole's realization (and it fits everything):** plug power into an OFF unit → PMIC wakes the SoC → **U-Boot runs first**. The **factory** U-Boot has a **charge-screen mode**: detects "woke only because a charger was inserted, no power-button press" → shows the **battery animation** (charging symbol), then the symbol clears and the **red LED stays on** in a low-power charge state. **That animation IS the 'charge, don't boot' branch.** A U-Boot without it has no stop-here path → it boots the whole OS = the **"it turns itself back on / restarts when I plug it in while off."**

## 👁️ OBSERVED ON STOCK HARDWARE (not just theory — Cole watched it 7/31)
Cole pulled OUR OS chip, powered the unit on the **original/stock** firmware for a second, then powered off — and the **charging animation came up all by itself**. That's the stock U-Boot's charge-screen branch firing on the power event exactly as designed. On OUR version that same event has no animation/charge branch to land on, so it boots the whole device instead. He literally saw the correct behavior happen on stock = strong confirmation the missing branch is the cause.

## Why it fits our work
- That charge-screen/animation lives in the **factory charging bootloader `ba36895…`** — the exact one we identified as "charging" and baked in ([[ragnarok-chargefix-bootloader]]).
- The **wrong non-charging `8b667457…`** (RG52-mini config) that shipped on the **7/28 chip** lacks the branch → a unit on that bootloader restarts. So **the restart = the device is running the wrong bootloader**, and our already-baked fix (ba36895) is what restores the animation.
- **Unifies three symptoms into one cause:** (1) restart-on-plug-while-off, (2) no charge LED red-dot in the OFF state, (3) missing battery animation — all = the missing U-Boot charge-screen. [[ragnarok-charge-led-red-dot.md]]
- ⚠️ **Supersedes** the earlier "restart fixed via `ragnarok-pmic-poweroff.service`" claim ([[ragnarok-fullshutdown-charger-restart-FIXED]]) — that was reverted and the restart returned, so that was NOT the real fix. This bootloader-animation cause is the better explanation.

## STILL TO VERIFY (don't assert as done)
- Confirm the baked `ba36895` U-Boot binary actually **contains** the charge-screen/animation code (strings: charge/battery/bmp/resource/power_on cause) and the wrong `8b667457` lacks it. (First attempt blocked by inline-`$VAR` eating in `wsl bash -c` — REDO with a script file.)
- Final proof is a **HW test**: flash the build with `ba36895` baked, plug in while OFF → expect battery animation + red LED + NO boot. Cole's device stays off until it's ready to test. [[ragnarok-dtb-pass-tested-targets]]
