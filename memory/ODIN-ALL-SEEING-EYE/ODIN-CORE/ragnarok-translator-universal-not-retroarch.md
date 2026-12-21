---
name: ragnarok-translator-universal-not-retroarch
description: "⛔⛔ Cole 8/9, FURIOUS + repeated across MANY sessions: his translator = 'ODIN'S ALL-SEEING EYE' (renamed from Babel Fish 8/9 — Odin's eye saw all realms). It is a UNIVERSAL on-screen OCR→translate→overlay that works in EVERY emulator / standalone / core / game. It has NOTHING to do with RetroArch. NEVER bring up the RetroArch AI-Service / vgtranslate when he says 'translator' — it enrages him every time. TWO translator things exist in the tree; do not confuse them."
metadata:
  node_type: memory
  type: feedback
  originSessionId: cee694c3-58cf-4093-8854-5de409bed7e1
  modified: 2026-08-09T09:32:20.000Z
---

# ⛔ THE TRANSLATOR = ODIN'S ALL-SEEING EYE = UNIVERSAL, *NOT* RETROARCH (Cole 8/9)

**Cole, furious, 8/9 (has said it many times):** *"My universal mother-fucking translator has not a god damn thing to do with RetroArch. We've gone through this time and time again."* Renamed **Babel Fish → Odin's All-Seeing Eye** (his eye translated everything / saw all nine realms).

## The TWO translators — never mix them up
1. **RetroArch AI Service** = `packages/ragnarok/ragnarok-autotranslate/sources/vgtranslate-server.py` (implements RetroArch's AI-Service HTTP contract on :4404) + the menu toggle `ai-translate.sh` (flips `global.ai_service_enabled`, SELECT+Y). **Works ONLY inside RetroArch cores. This is NOT the one Cole means. NEVER offer it / bring it up when he says "translator."**
2. **ODIN'S ALL-SEEING EYE = the UNIVERSAL one** = the on-screen **grim → OCR (tesseract) → keyless Google translate → wlr-layer-shell/Sway click-through overlay** (+ TTS, lang-picker). Works over EVERY emulator/standalone/game. This is the "second one, already built" Cole keeps referring to and the base for the new feature set. Spec: [[ragnarok-autotranslate-REAL-SPEC]].

## 🔴 8/9 EXHAUSTIVE SEARCH FINDING (source + ALL of E:\Files, by name AND content)
The universal Odin's-Eye program is **NOT in the OS source and NOT in E:\Files** — content grep for `grim|wlr-layer|tesseract|zwlr_layer` = ZERO hits anywhere. Only the RetroArch one (#1) is in the files. **Per Cole's word (his claim outranks my search): it IS built — so it exists as a LIVE script ON HIS DEVICE (`/storage`) that was NEVER baked back to source** (same root cause as every other revert this session). → **TO RECOVER: SSH `/storage` on his GO, find the universal translate script, BAKE it to `packages/ragnarok/ragnarok-autotranslate/sources/` as a real patcher/service so it survives a flash.** Then build the Odin's-Eye upgrades (single-button language cycle, universal Noto font fallback, auto-scale, cache flush + TTS) ON TOP — verified vs his own working keyless endpoint in vgtranslate-server.py (`https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=%s&dt=t&q=%s`), on Sway (wlroots → wlr-layer-shell supported). ⛔ The pasted Google roadmap had the classic mangled URLs + wrong init (init.d not systemd) + wrong input node — fix from HIS system, don't copy it. [[ragnarok-google-answers-analysis-0806]]
