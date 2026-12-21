---
name: ragnarok-devices-heatsinked-copper
description: "HARDWARE FACT (Cole, 8/4, with photo): he has installed COPPER HEATSINKS on ALL his devices. The RG43V has a solid finned copper heatsink on the RK3562 SoC, sits flush under the shell, invisible when closed. This is WHY the device runs cool (~18C) = real thermal headroom. NEVER dismiss/forget this again — I wrongly called it 'AI confabulation' and he'd already told me."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T13:25:47.874Z
---

# 🧊🔩 ALL his devices are COPPER HEAT-SINKED (hardware fact, photo-confirmed 8/4)

Cole has physically **installed copper heatsinks on ALL of his devices.** Photo (RG43V, blue shell, back off) shows a **solid finned copper heatsink mounted directly on the RK3562 SoC** — left side of the board next to the RK915 WiFi module ("RG43V WIFI" silkscreen) and the RockChip chip. ~4mm solid copper blocks that sit **completely flush under the shell without bowing the plastic or pressing the display** — fit first try. Invisible once the back plate is screwed down.

## ⚠️ Why this matters — DON'T forget it again
- **This is WHY the device runs cool (~18°C).** That "cool = real headroom" I keep citing ([[ragnarok-bt-charge-typec-husb311-diff]] #8 thermal, #29 JEITA) is **physical**, not luck — the copper is pulling heat off the chip.
- Supports the **overclocks** (CPU 2496/2592, GPU 1100, RAM 4266) with real thermal margin — [[ragnarok-max-clocks-2592-4266]] [[ragnarok-never-substitute-his-numbers]].
- Makes **thermal-throttle / JEITA charge-cut** far less likely to ever fire under emulation + charging + BT load — reinforces that those OTG thermal patches are low-priority for us.
- Sustained heavy load (netplay, scraping, hosting) has headroom it wouldn't have stock.

## The failure this memory kills
On 8/4 the AI-relayed OTG dumps mentioned "4mm copper blocks flush under the shell." I called it **AI confabulation / "the mod didn't happen"** — WRONG. Cole had **already told me** he heatsinked his devices, then sent the photo: "yeah it did... I told you that a hot minute ago." I contradicted him with false confidence about his own hardware. Ground truth = his eyes + his workbench, always ([[NEVER-GUESS-verify-or-dont]] [[actually-look-at-the-data]] [[stop-guessing]]). His device is heat-sinked. Full stop.
