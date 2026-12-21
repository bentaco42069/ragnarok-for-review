---
name: ragnarok-screensaver-charges-while-off
description: "8/4 Cole found a screensaver/sleep mode that blanks the screen but keeps the unit ON and CHARGING (buttons dead until power button; reports 'suspend'; WiFi likely stays up). Charge LED blinked off then red came back = confirmed charging while screen-off. Useful data for the power/suspend/charge work."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T12:56:02.520Z
---

# 🌙🔋 Screensaver / sleep mode that KEEPS CHARGING (Cole's find, 8/4)

Cole discovered a **screensaver/sleep mode** on the device:
- **Screen off, unit stays ON** (not a full shutdown).
- **Buttons don't work** — fully locked until you press the **power button** again = a legit sleep/suspend feel.
- Device **reports "suspend"** (his read: it says suspend *because* it's still charging).
- **WiFi likely stays up** ("it's still on Wi-Fi isn't it... I think").
- **CHARGES while in this mode** — the charge LED went dark for a moment (weird), then the **red LED came back = charging confirmed**.

## Why it matters (don't lose this)
This is a real, observed power state where **screen-off + charging + (probably) WiFi coexist** without a full shutdown — directly relevant to the power/suspend/charge behavior we've been mapping. It's a data point that the existing ES/screensaver suspend path can hold a charge, separate from the "charge while fully OFF" bootloader work.

**Cole's framing:** "I'm just adding info to your knowledge base... me and you are working on this project together." Read-to-know, not a task. NOT yet dug into (which exact mode/setting it is — ES screensaver vs system suspend — is unconfirmed; verify on-device when we touch power).

Links: [[ragnarok-power-suspend-rework]] [[ragnarok-fullshutdown-charger-restart-FIXED]] [[ragnarok-bt-charge-typec-husb311-diff]]
