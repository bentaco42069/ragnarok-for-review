---
name: bentaco-windows-key-armourycrate
description: "Cole's Windows KEY going dead on his ROG (BENTACOSROG) = ASUS WinKeyStatus LOCK. THE VALUE IS 0=UNLOCKED(works), 1=LOCKED(dead). FIX PROVEN 8/26: set HKCU WinKeyStatus=0 + restart ASUSOptimization service; it held + key worked (Cole confirmed 'it worked finally'). Recurs on reboot/ASUS update."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-26T18:00:33.492Z
  originSessionId: 65f2f948-efef-46b7-9d64-a76a50f02afb
---

# ⌨️🪟 WINDOWS KEY DEAD ON HIS ROG = ASUS `WinKeyStatus` LOCK → set to `0`

**Symptom (recurs):** Cole's physical **Windows key does nothing** ("Windows button not working"). Recurs after reboot / ASUS update.

## ⛔ THE 0/1 MEANING — I HAD IT BACKWARDS; THIS IS THE CORRECT, PROVEN ONE (2026-08-26)
`HKCU\SOFTWARE\ASUS\Armoury Crate Service\SystemFeature\WinKeyStatus`
- **`0` = UNLOCKED → the Windows key WORKS.**
- **`1` = LOCKED (Win-Key-Lock ON) → the Windows key is DEAD.**
Confirmed by Google Pro (G-Helper / ASUS ACPI config semantics) AND by the live machine: it read `1` while his key was dead; setting it to `0` brought the key back — **Cole: "It worked finally."**
🔴 **My earlier note said the opposite (0=disabled/1=enabled) and told me to "set it to 1" — WRONG. Following it, I set `1` and LOCKED his key myself** = the "you turned off my Windows button" he felt. NEVER write `1` to fix this. **`0` is the fix.**

## ✅ THE FIX THAT WORKED (his-eyes confirmed 8/26)
```
Set-ItemProperty 'HKCU:\SOFTWARE\ASUS\Armoury Crate Service\SystemFeature' -Name WinKeyStatus -Value 0 -Type DWord -Force
# then ELEVATED (silent RunAs, ConsentPromptBehaviorAdmin=0 -> no UAC):
Restart-Service ASUSOptimization -Force
```
- Value read back **0 before AND after** the restart — it **held** (did NOT revert). On THIS setup (ArmouryCrate app removed) the registry value sticks; the `ASUSOptimization` restart makes the ASUS System Control Interface re-apply the unlock to the EC. Key worked immediately — **no reboot / sign-out needed.**
- Fallbacks if a future recurrence doesn't take from the registry alone: **Fn + Win** (hardware EC toggle, no revert) or **G-Helper** (clean ACPI toggle).

## ⚠️ SIDE EFFECT — restarting `ASUSOptimization` BREAKS Win+H voice typing (proven 8/26)
Restarting `ASUSOptimization` (part of this Win-key fix) makes Windows **voice typing (Win+H) lose its mic-endpoint binding** → the pop-up spins forever / mic won't turn on (Google-Pro-confirmed: the ASUS System Control Interface's audio-array init disrupts the speech container's endpoint). Cole hit this exactly. **After restarting ASUSOptimization, also `Stop-Process -Name TextInputHost -Force`** so the voice host respawns clean and re-binds — then Win+H works again. The mic DEVICE is unaffected; it's purely the voice-typing host's binding. [[bentaco-mic-sf558-settings]]

## STATE OF HIS MACHINE (live, 8/26)
⚠️ **ArmouryCrate is NOT fully gone.** Cole deleted the APP, but these ASUS **services still run**: `ArmouryCrateControlInterface`, `AsusAppService`, `ASUSOptimization`, `ASUSSoftwareManager`, `ASUSSwitch`, `ASUSSystemAnalysis/Diagnosis`, `AsusPTPService` + drivers `AsusPTPDrv`, `AsusSAIO`, `ATKWMIACPIIO`. That enforcement layer (System Control Interface + EC) is what locks/unlocks; the registry value is just the mirror it reads. ATK WMI class = `AsusAtkWmi_WMNB` (root\wmi) — not needed, the registry+service path worked.

## AUDIT LEDGER — the RED HERRINGS (all read clean, 8/26)
Scancode Map ✅clear · NoWinKeys ✅clear (HKCU+HKLM) · keyboard UpperFilters = only `kbdclass` (NO ASUS filter) · PowerToys KBM ✅none · Razer ✅none. ONLY the ASUS `WinKeyStatus` lock. Also present, unrelated: `ROGKeyStatus=1` (leave it).
**⛔ My see-through/frost scripts are NOT the cause** (seethru.exe, ragnarok-claude-frost.exe, voicebox-frost.ps1, library-frost.ps1 — pure window-alpha loops, zero keyboard hooks).

[[bentaco-pc-wallpaper-and-claude-frost]] (=BENTACOSROG / ROG Flow Z13) [[windows-silent-elevation]] [[bentaco-mic-sf558-settings]]
