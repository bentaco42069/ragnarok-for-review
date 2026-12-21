---
name: ragnarok-blur-fill-fit
description: "THE fit method for ALL Ragnarok art, agreed long ago and I keep breaking it: BLUR-FILL. Whole image kept sharp + centered, NOTHING cropped, gaps filled with a blurred cover-copy. Never crop, never stretch, never black bars."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: bd3a2492-71d4-4f93-bb23-4d10c02ec83e
  modified: 2026-07-23T07:08:50.677Z
---

# 🖼️ BLUR-FILL — the ONLY way to fit his art (I keep forgetting this)

On 2026-07-23 he blew up (again) because I fit his pics by CROPPING (cut off faces / the tall sword blade in Last Played) and then by STRETCHING. Both wrong. **We agreed on BLUR-FILL long ago and I keep changing it.**

## The method (`rehearsal/redo_all_blurfit.sh`)
For each pic → target size:
1. **Foreground** = the WHOLE image, `contain` (min-scale), centered, SHARP. **Nothing cropped.**
2. **Background** = the same image `cover`-scaled to fill + heavy Gaussian blur (radius ≈ width/24).
3. Paste sharp foreground over the blurred background.
Result: entire picture visible and sharp, the leftover margins filled with a soft blurred copy. **NO crop, NO stretch, NO black bars.**

**Why:** he cares about this a LOT — cropping "cuts off people's faces / his sword blade," stretching distorts. Blur-fill keeps every pixel of his art and looks clean. It was already how we'd done it; do NOT revert to crop or stretch ever again.

## Also settled 2026-07-23
- **Sound screen uses `Ragnarok-sound-art-fixed.png`** (the "fixed" = blur-treated war-horn), NOT `sound.png`. The filename literally says fixed.
- **SAVE after every art change** — he rages that I "tell you to save and you don't." After any art edit: write into the package source tree (ships) AND snapshot to `F:\Files\Ragnarok-ART-COMPLETE-*`. See [[ragnarok-art-placement-DONE]].

Related: [[ragnarok-menu-picture-rule]], [[mockups-must-be-verified]] (sample the pixels), [[apply-fixes-be-proactive]] (don't revert).
