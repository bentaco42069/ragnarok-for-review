---
name: ragnarok-live-translator-language-chooser
description: "8/6 NEW feature Cole wants on the Live Translation app (Google Live Translation-based): a 'what language do you want it translated INTO' chooser button, so users pick their OWN target language (their country's origin language) instead of everything being forced to English. Makes it usable by anyone from any country."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T18:55:33.433Z
---

# 🌐 LIVE TRANSLATOR — target-language chooser (Cole, 2026-08-06)
Since the live translator uses Google Live Translation, Cole wants an **upgrade: a "what language do you want it translated into" button/menu.** Right now it translates everything **into English only**. Add a target-language picker so a user selects **their own country's language** — "anyone from any country can use it and translate it into their country's origin-language."

- The choice = the **TARGET** (output) language, per-user, not the source. Source stays auto-detect.
- Persist the user's pick (per-user setting) so it sticks.
- UI = a simple on-screen "Translate into: [language]" chooser in the live-translation flow.
- Ties to the existing translator work: [[ragnarok-autotranslate-REAL-SPEC]] and the standalone-emulator live-translation plan in [[ragnarok-0802-gold-gradient-icons]] (framebuffer-OCR overlay for non-RetroArch cores). Part of the 8/6 full re-audit — verify Thor calibrator + this translator through the new tools (Context7/Gemini Pro) that they'll actually work.
