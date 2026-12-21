---
name: mockups-must-be-verified
description: My PIL mockups silently dropped alpha and drew solid boxes — verify the renderer numerically before showing him or defending the build
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 46ddcdd2-2fe5-4da2-aa97-afa1408f1d90
  modified: 2026-07-20T03:10:10.402Z
---

When he says a visual is wrong, **test the renderer before defending the build.**

On 2026-07-19 he asked for the prompt box to be see-through. I changed the C++, lowered
the alpha three separate times, and each time showed him a render and said it was done.
Every one of those renders was a **solid box**. `ImageDraw.Draw(im, "RGBA").rectangle(fill=(r,g,b,a))`
on an RGBA image **throws the alpha away** and stamps opaque. Translucent shapes must go
onto their own transparent overlay and be combined with `Image.alpha_composite`.

He had to tell me twice, the second time angry — "It's like I didn't tell you to make that
fucking prompt window See through transparent" — before I tested it instead of eyeballing.
A four-line test comparing the output pixel to the arithmetic blend found it immediately.

**Why:** eyeballing my own render is not verification. A mockup is a program and it can be
wrong; when it is, I confidently show him something false and burn his time arguing about
a setting that was never the problem. This is [[NEVER-GUESS-verify-or-dont]] applied to
pictures, and it is exactly the "empty/odd result = suspect MY command first" reflex.

**How to apply:** before showing any render that demonstrates transparency, opacity,
blending, or a colour change — sample the pixels and compare against what the numbers
say it should be. If they disagree, the mockup is broken, not the build. Say so plainly
and fix the mockup. Never let "I set the value" stand in for "I saw it take effect."
Related: [[ragnarok-my-flaws]], [[show-assets-before-using]].
