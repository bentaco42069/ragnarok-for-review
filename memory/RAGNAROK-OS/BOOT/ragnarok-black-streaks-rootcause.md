---
name: ragnarok-black-streaks-rootcause
description: "The boot black streaks = console=tty0 fbcon drawing opaque black-backed text over the rocknix-splash fb image. Fix = draw text FROM the splash program + drop console=tty0."
metadata:
  node_type: memory
  type: project
  originSessionId: 15f4aa7d-205d-4d82-83ad-a579568a4e39
---

# 🩸 THE BLACK STREAKS — root cause (confirmed 2026-07-17) and the ONLY correct fix

I "fixed" this sloppily 3+ times and he kept catching it still there. Here is the actual mechanism, proven by reading the tree:

**What draws the image:** `packages/tools/rocknix-splash` is a small C program (`sources/main.c`, his own art in `ragnarok_logo.h`) that **blits the fire-Viking raster straight to `/dev/fb0`**. One-shot image blitter — NO text, NO progress capability.

**What makes the streaks:** `EXTRA_CMDLINE` in `devices/RK356X/options` has **`console=tty0`**. That puts the kernel+systemd text console (fbcon) on the framebuffer, and fbcon renders every character as an **opaque black cell** on top of the splash image. Those black-boxed status lines ARE the "streaks." **There is NO way to make fbcon text transparent** — it owns the fb and paints its background color. My old `ragnarok-boot-progress` script made it worse with `\033[2J` (clears whole screen to black).

**Why I kept whiffing:** I tried to quiet/hide the console (loglevel, disabling my script) — but as long as `console=tty0` is set, ANY boot text = black boxes over the image. You cannot have fbcon text AND a clean image. They are mutually exclusive.

## THE FIX (do in the build AFTER 2496 is confirmed)
He wants BOTH: a clean fire-Viking image AND "words and numbers that run up the screen" so it never looks frozen. The only way to get both:
1. **Remove `console=tty0`** from EXTRA_CMDLINE (keep `console=ttyS2,1500000` for serial debug). This kills the fbcon streaks — image stays pristine.
2. **Extend `rocknix-splash/sources/main.c`** to render a small progress line itself: draw glyph pixels ONLY (transparent over the image, never a filled black box), using a tiny embedded bitmap font. main.c already has the /dev/fb0 pixel-write code — reuse it.
3. **Feed it progress**: a lightweight service (or the existing ragnarok-bios flow) calls the splash binary with a %/message at boot milestones so numbers climb over the image.

NOT plymouth (not in this build) and NOT psplash. His splash program is the right home. See [[ragnarok-bios]]-area boot-progress work, [[ragnarok-my-flaws]] (stop declaring streaks gone without proof), [[bentaco-do-not-say]].
