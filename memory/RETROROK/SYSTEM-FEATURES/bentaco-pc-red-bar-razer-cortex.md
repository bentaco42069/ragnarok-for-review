---
name: bentaco-pc-red-bar-razer-cortex
description: "The RED border around the Claude app window on his PC = Razer Cortex's window-capture/overlay indicator. NOT Xbox Game Bar, NOT Phone Link (both ruled out by controlled test). Stopping Cortex removes it."
metadata: 
  node_type: memory
  type: project
  originSessionId: 642707ec-a348-453c-a4c6-c3c23a28c5d4
  modified: 2026-08-16T05:53:29.676Z
---

**Symptom:** a thin RED line hugging the Claude app window's rounded corners; Cole said it appeared "when I try to save my Viking" and that it "didn't used to be there." He was FURIOUS because I first GUESSED it was Xbox Game Bar, said "fixed," and it wasn't — I hadn't looked at anything. [[NEVER-GUESS-verify-or-dont]] [[stop-guessing]]

**ROOT CAUSE (PROVEN 2026-08-16 by a controlled test, not guessed): Razer Cortex.**
- Disabled Xbox Game Bar (`GameDVR_Enabled=0`, `AppCaptureEnabled=0`) → red bar STAYED. So it was never Game Bar.
- Force-stopped Phone Link (`PhoneExperienceHost`) → red bar STAYED.
- Stopped ALL Razer/Cortex services (`CortexLauncherService`, `Razer Elevation Service`, `Razer Game Manager Service 3`, `RzActionSvc`) → **red border VANISHED.** Only variable changed = Razer, so it's Cortex. Its game-detection hooks the Claude window as a "game" and Windows draws the capture border around it.

**Diagnostic method that WORKS (do this, don't theorize):** screenshot the live desktop via .NET `[Drawing.Graphics]::CopyFromScreen` → save PNG → Read it → crop the seam to compare before/after. This is the PC equivalent of "LOOK." Guessing without a screenshot is what set him off.

**Silent elevation CONFIRMED working this session** ([[windows-silent-elevation]]): `Start-Process powershell -Verb RunAs -WindowStyle Hidden` elevated with NO UAC prompt (his `ConsentPromptBehaviorAdmin=0`); elevated script stops the services + screenshots, logs to a file I poll. whoami came back `bentacosrog\benta` elevated.

**State / permanent fix (pending his pick):** Cortex is currently force-STOPPED (temporary — returns on reboot since services auto-start). Permanent options offered: (1) set Cortex services to not auto-launch (I can do it, reversible), (2) he turns off Cortex's in-game overlay/FPS/GameCast in its settings, (3) uninstall Cortex if unused. UPDATE THIS once he chooses.

**Do NOT flag the faint orange/gold bleed at the top edge** — that's his intended SEE-THROUGH windows over the fiery wallpaper, not a bug. [[bentaco-gold-terminal-text-and-seethrough-intended]]
