---
name: bentaco-phone-custom-font-blocked
description: "DEFINITIVE: Cole's phone (Samsung Galaxy S25 Ultra, SM-S938U1, One UI 8.5 / Android 16, July 2026 patch) CANNOT take a custom system font -- Samsung hard-blocked it (CVE-2026-20989) and his US model can't be rooted. Do NOT send him through zFont/zFile again. What DOES work: use the font inside apps (Canva/art)."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 0107d9ea-61ed-4428-a51c-0688efde6b58
  modified: 2026-08-19T07:44:24.885Z
---

# 📱🔤 Custom SYSTEM font on Cole's phone = IMPOSSIBLE (proven 2026-08-19, 3am session)

**His phone (from his own About-phone screenshots, definitive):** Samsung Galaxy S25 Ultra, model **SM-S938U1** (US unlocked, Snapdragon), **One UI 8.5**, **Android 16**, **security patch July 5 2026**, SELinux **Enforcing**, Knox 3.13. Carrier-unlocked, NOT rooted.

## The definitive answer (researched to proof across 6 sources + zFont devs)
- One UI 8.5 patched font-loading as security fix **CVE-2026-20989**: the system validates the font package's signing-cert SHA-256 against Samsung/Monotype hardcoded values. Anything else → the **"This font is not supported. Contact the font provider."** popup at the APPLY step.
- Three-layer block: cert-hash check + **fs-verity** (kernel) + **SELinux enforcing**. zFont/#mono/FlipFont all dead on 8.0/8.5.
- **zFont's own devs: non-root One UI 8.5 no longer supported.** XDA "every non-root approach tested" thread = ALL blocked. Only root could maybe work, and even that's unconfirmed.
- **Root is ALSO out on his model:** SM-S938U1 = US Snapdragon unlocked = **bootloader locked, no OEM-unlock allowed → cannot be rooted.** Both doors welded shut on this exact device.
- Sources: 9to5google.com/2026/03/31, sammobile (closed the loophole), xdaforums OneUI-8-5-font-bypass-research-4782338, androidsage 2026/04.

## What the zFont flow LOOKED like (so I recognize it next time)
Font installs fine and even shows in **Settings → Font size and style** rendered in the font ("Valhagreat(zFont)") — but selecting it throws "not supported" and offers Delete. That is NOT a build/target mismatch to chase; it's the cert gate. Also hit **Samsung Auto Blocker** ("Unknown app blocked") stopping the zFile sideload — real, but irrelevant since the apply is blocked anyway.

## ✅ What DOES work (this is the path to offer)
- The font is already on his phone: **`Valhagreat.ttf`** in `Download/` and `Download/Received from PC/SuperX/` (delivered via CrossDevice/Phone Link). Find files via **My Files** app, NOT the "Downloads" app (that only lists browser downloads).
- **Any app that imports fonts** (Canva, art/design apps) will use it fine — outside Samsung's system lock. For making his Viking art on the phone, that's the answer.
- **OTF→TTF conversion** (zFont/most tools need TTF, reject OTF): tools installed this session — `otf2ttf` (pip --user) + fontTools 4.63. Source `%LOCALAPPDATA%\Microsoft\Windows\Fonts\ValhagreatFull.otf` (104 glyphs, patched) → TTF validated (glyf, all letters/nums/punct present). Script/output in scratchpad.

## ⚠️ Lessons (he was RIGHT — I failed the research skill)
- I sent him through the whole zFont→zFile→Auto-Blocker runaround at 3am BEFORE pulling his One UI version and hitting this definitive wall. **Get the device's exact OS version FIRST, then research to a definitive device-specific yes/no BEFORE building/instructing.** research-loop-until-solved + stop-guessing.
- The Claude phone app is a **window into the PC session** (per Anthropic docs) — it does NOT let me tap/drive his phone. SSH/ADB don't help either (non-root = no system-font write). Don't imply I can operate his phone.

Related: [[bentaco-viking-code-font-valhagreat]] [[bentaco-phone-superx-delivery]] [[bentaco-remote-control-phone]] [[bentaco-firefox-browser-pro]]
