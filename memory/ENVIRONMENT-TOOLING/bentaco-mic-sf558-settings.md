---
name: bentaco-mic-sf558-settings
description: "His mic is the SF-558 USB (class-compliant, no driver needed). Fixed 8/18 by turning OFF audio enhancements and DISABLING the Realtek built-in array. The 'Saramonic Air SE' in the device list is a GHOST - not his mic. Level is 96 and still hot."
metadata: 
  node_type: memory
  type: reference
  originSessionId: ac17bd6c-b597-4420-b269-675e7dd88781
  modified: 2026-08-28T21:48:25.096Z
---

# 🎤 His microphone — the SF-558 (fixed 2026-08-18)

## ⛔⛔ 2026-08-28 HARD LESSON — NEVER force-stop `Audiosrv`, and the built-in mic re-enable via registry DOES NOT WORK
- **NEVER `Stop-Service Audiosrv -Force`.** It cascades and force-stops its dependents — **`RtkAudioUniversalService`** (Realtek audio) and **`AarSvc` / `AarSvc_d6c0c`** (Agent Activation Runtime = **Windows Win+H voice typing**). I did this trying to re-enable the built-in mic; only Audiosrv+AudioEndpointBuilder came back, so **Win+H's mic broke** while the in-app mic still worked. FIX = start `RtkAudioUniversalService` + `AarSvc_d6c0c` back (elevated); `AarSvc` (template) staying Stopped is normal, `AarSvc_d6c0c` (per-user instance) must be Running.
- **Re-enabling the built-in "Microphone Array" via the registry `DeviceState` FAILS — PROVEN 3× on 8/28** (plain write, write+restart, AND stop-service-first all read back `268435457`; the audio service re-derives the disabled state). ⛔ Do NOT poke `MMDevices\...\Capture\{guid}\DeviceState` — it never sticks. The ONLY working enable = the **Sound control panel**: `mmsys.cpl` → **Recording** tab → right-click → **Show Disabled Devices** → right-click **Microphone Array** → **Enable** (Cole can do it in 10s; SF-558 stays default so the built-in only kicks in as fallback when SF-558 is unplugged). The Microphone Array endpoint GUID = `{752e71fe-0da2-4856-bc30-38adca63de74}`.


**His mic is the `SF-558`** — a USB-A plug-in mic, USB `VID_1B3F&PID_0906`.
It is **class-compliant**: it uses Microsoft's built-in `USB Audio Device` driver
(10.0.26100.8972, 21 Jul 2026). **There is no vendor driver and nothing to install** —
don't go hunting for one.

**⚠️ "Microphone (Saramonic Air SE)" in the device list is a GHOST entry.** It is NOT
plugged in and is NOT his mic. I misread it as his mic the first time and he corrected me.
Filter to `-PresentOnly` before saying anything about his hardware.

## His symptoms and what actually caused them
- *"doesn't seem to hear every word I say sometimes"*
- *"it hears my TV way too easily over me"*

**Two real faults, both found and fixed:**
1. **"Enable audio enhancements" was ON** for the SF-558 → the voice-processing pack
   (`VocaEffectPack` was attached in its FxProperties) gated his quieter words.
   **Now UNCHECKED.**
2. **The Realtek built-in "Microphone Array" was live** alongside it — omnidirectional,
   aimed at the room, so it was the one hearing the TV. **Now DISABLED**
   (Device Usage → "Don't use this device"). Stereo Mix was already disabled.

Already correct, left alone: exclusive mode + priority ON, AGC OFF (Custom tab),
format **1 channel / 16-bit / 48000 Hz** — correct for a mono voice mic on Windows.

**He confirmed afterwards: "My microphone seems to be working better so I'm happy."**

## 🔴 Still open
**Input level is 96** — very hot, which itself carries background noise. Deliberately NOT
changed: that needs his ears, not a number I pick. If words start dropping again, try
75–85.

## ⚠️ How to change these — the registry route does NOT work
Editing `HKLM\...\MMDevices\Audio\Capture\{guid}` **fails silently even elevated** —
those keys are SYSTEM-owned and need ownership taken. Don't bother.
**Use the Sound control panel instead:** `rundll32.exe shell32.dll,Control_RunDLL mmsys.cpl,,1`
— it is NOT a browser, so computer-use can drive it at full tier. Its window is owned by
`rundll32.exe`, so request access to **rundll32.exe** or the window stays hidden.

Backup of all capture settings before the change:
`E:\Files\MicSettingsBackup\mic-capture-backup-*.reg` (restore with `reg import`).
