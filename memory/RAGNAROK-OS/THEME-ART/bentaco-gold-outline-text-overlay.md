---
name: bentaco-gold-outline-text-overlay
description: "SOLVED-path (2026-08-22) for Cole's gold-text-with-black-outline: NOT a theme (can't outline) and NOT Windhawk-injection (his Smart App Control blocks unsigned injected DLLs). The shippable way = a see-through CLICK-THROUGH OVERLAY that redraws the text itself in gold with a black outline (WPF geometry: black stroke + gold fill). Proof rendered + shown. Build into Bentacos Viking Gilded Age."
metadata:
  node_type: memory
  type: project
  originSessionId: a2022ba7-b8dd-4692-988f-14d5486d3a28
  modified: 2026-08-22T17:59:30.687Z
---

**Cole's long-walled item = gold system text WITH a BLACK OUTLINE. Resolved the APPROACH 2026-08-22 (research to proof, his Google Pro + my own logs):**

**Two dead ends (proven, don't retry):**
1. **Themes / SecureUxTheme** = can recolor text ~60-70% but **CANNOT outline** — Windows theming has NO text-outline property (`TEXTOUTLINECOLOR`/stroke don't exist). Matches my 8/5 Gemini notes [[bentaco-pc-seethrough-windows]].
2. **Windhawk-style INJECTION** (inject a DLL into every process, hook text drawing) = the only way to restyle *every* app's text, BUT **his Smart App Control BLOCKS it** — SAC kills the unsigned injected/mod DLL with `STATUS_INVALID_IMAGE_HASH` and crashes the apps (confirmed Windhawk GitHub issues #750/#696; his exact setup). That is WHY Windhawk failed / he deleted it. Baking injection into his app won't ship to SAC machines. (Windhawk installer still at `C:\Users\Benta\Downloads\windhawk_setup.exe`.)

**THE SHIPPABLE WAY (no injection → SAC-safe → one install, built into his app):** a transparent, **click-through, topmost overlay** window (`WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOPMOST | WS_EX_NOACTIVATE`) that **redraws the text itself** in gold with a black outline ON TOP of the target. Same family as his see-through helper (external Win32, no injection) which already runs under his SAC. Because the overlay draws the glyphs itself, it CAN do the outline (a theme can't).
- **Render technique (PROVEN, proof PNG rendered + shown to Cole 8/22):** WPF/.NET, no compile needed → runs via signed powershell (SAC-safe, like his other keepers). `FormattedText.BuildGeometry()` → `DrawGeometry(null, blackPen~4px, geo)` for the outline, then `DrawGeometry(goldBrush, null, geo)` for the fill. Gold `#FFCE3A`. Reads clean on light AND dark. (DirectWrite `GetGlyphRunOutline` is the C++ equivalent.)
- **Positioning:** track targets with `SetWinEventHook` (EVENT_OBJECT_LOCATIONCHANGE / EVENT_SYSTEM_FOREGROUND) to keep the overlay text over the real labels; hide over fullscreen apps.
- **Realistic scope:** an overlay precisely covers **known-position targets** — best = **desktop icon labels** (his Viking desktop, highest value) + his own program windows. Covering literally EVERY text label in EVERY app needs injection (SAC-blocked), so overlay = desktop + targeted, phased.

**STATUS:** approach proven + render shown; **live overlay NOT built yet**. Build it into [[bentaco-viking-gilded-age-app]] as the real "Gold text (gold letters, black outline)" engine (currently just a placeholder flag). Same overlay tech is the likely path for the see-through **Win32 voice popup** (Win+H) too. [[bentaco-pc-seethrough-windows]] [[bentaco-dont-coat-build-into-theme]]
