# 🎮 RETROROK HOTKEYS (PC) — Cole's Set
*Recovered from Thor Controls, session 91b8ceaa · set 2026-08-13 · printout 2026-08-29*
*Cole confirmed: "mostly the right list."*

---

## ⚔️ TIER 1 — FUNCTION · hold the **PS** button  ✅ CONFIRMED / SAVED
The PS button is the hotkey-enable (btn 5). Hold it and press:

| Press | Action |
|---|---|
| PS + Triangle | RetroArch menu |
| PS + Circle | Pause / resume |
| PS + Cross | Mute |
| PS + D-pad Down | Save state |
| PS + D-pad Up | Load state |
| PS + D-pad Left / Right | State slot − / + |
| PS + R1 | Fast-forward |
| PS + L1 | Slow motion |
| PS + L3 | Screenshot |
| PS + Select | Close content |
| PS + Start | Reset |
| PS + (button 20) | FPS toggle |
| PS + R3 | 🔮 AI Service → **Odin's All-Seeing Eye** |
| PS + Square | Netplay host |
| PS + (button 15) | Netplay chat |
| PS + R2 / L2 | Netplay watch / ping |

> ⚠️ **Save / Load direction:** every saved config (Thor, controller_hotkeys.yml, handheld) currently has **Save = D-Down, Load = D-Up** — the values set in the Thor dialog on 8/13. Cole to confirm if flipped. One-line change.

---

## ⚔️ TIER 2 — SELECT · hold **Select**  🔨 TO BUILD
## ⚔️ TIER 3 — START · hold **Start**  🔨 TO BUILD

*PC RetroArch natively allows only ONE hotkey layer. The OS's three layers (Function / Select / Start) come from a background gamepad daemon (`rocknix-hotkey` / gptokeyb), not a RetroArch patch. To get all three tiers on PC, a Windows gamepad-hotkey daemon must be built — then Select-hold and Start-hold get filled key-by-key, exactly like Tier 1.*

---

## 🚪 EXIT — independent of the tiers
| Press | Action |
|---|---|
| **Select + Start (DOUBLE-press)** | Exit the game |

*`input_quit_gamepad_combo = 4`, checked separately from the hotkey button, press-twice — exactly like the OS.*

---

### Notes
- **Universal mandate:** hotkeys must work in EVERY emulator/core/standalone, not just RetroArch — which is why the multi-tier layer is a daemon (works everywhere), not a RetroArch-only config.
- **Saved copies:** Desktop, E:\Files, RetroBat, the OS build, and memory. OS/handheld version is the companion file `RETROROK-HOTKEYS-OS.md` (Function button instead of PS).
