---
name: ragnarok-keyboard-selector-fix
description: "8/4: fixed the on-screen keyboard's invisible selector + blacked-out letter (Cole's photo). Root cause = the see-through keyboard edit left the SELECTED key a faint gold fill (alpha C8) with a near-black letter over artwork. Fix = new idempotent patcher ragnarok-keyboard-selector.py (wired package.mk) forces the focused see-through key to SOLID gold. Tested applies+idempotent; NOT yet eyeballed on a render."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T13:42:07.894Z
---

# ⌨️🥇 Keyboard selector fix — selected key now SOLID gold (2026-08-04)

## The complaint (Cole, photo)
On the on-screen keyboard (search / text entry): "the selector you can barely see and it
blacks out the color of the letter" + "the WiFi key symbol blending into the keyboard."

## Root cause (read from real ES source, not guessed)
`GuiTextEditPopupKeyboard` was made **see-through** (RAGNAROK edit in `0100-ragnarok-menu-bg.patch`:
panel center alpha `0x00`; `ButtonComponent` got an `mRagClear` "clear key cap" path making
UNFOCUSED keys transparent). The FOCUSED key still used the menu theme: fill = `selectorColor`
**FFCE3A at alpha 0xC8** (semi-transparent gold), letter = `selectedColor` **0x201704** (near-black).
Semi-transparent gold + dark letter over busy artwork = selector barely visible, letter blacked out.
`ButtonComponent::updateImage()` (es-core/src/components/ButtonComponent.cpp) drives it; focused fill
= `getCurBackColor()` = `mColorFocused`.

## The fix — BAKED
New patcher **`packages/ui/emulationstation/sources/ragnarok-keyboard-selector.py`**, wired in
`package.mk` line 447 (after `ragnarok-performance-sliders.py`). It adds an `else if (mRagClear &&
mFocused)` branch in `updateImage()` forcing the selected see-through key's fill to **SOLID gold**
`(ragBack & 0xFFFFFF00) | 0xFF`. So: selected key = solid gold, dark letter reads on it (the proven
menu look). **Only affects `mRagClear` keys (the keyboard); menu buttons fall through unchanged.**
- Idempotent (guard string "selected key on the see-through keyboard"); skip-safe (anchor gone -> MISS, build unaffected).
- **Tested** against the real built source: run1 DONE, run2 already; block verified correct.
- ⚠️ **NOT visually verified** (no render/device this session). Cole eyeballs the final on the build; alpha is easy to tune if he wants it less/more solid.

## STILL OPEN (deferred — needs a render to tune)
- **WiFi-icon bleed-through**: the transparent keyboard center lets the status-bar WiFi icon show
  through = his "WiFi key symbol blending in." Fix options (not done): hide the status bar while the
  keyboard is open, or nudge the panel center alpha up a touch. Left for a render pass so we don't
  guess the transparency Cole wants ([[ragnarok-carousel-gold-popups-DONE]] = he loves see-through).

Part of the reverts bake. [[ragnarok-complete-image-bake]] [[bake-and-save]] [[stay-in-scope]]
