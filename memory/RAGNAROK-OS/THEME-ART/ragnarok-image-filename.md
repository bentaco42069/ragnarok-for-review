---
name: ragnarok-image-filename
description: Image filename MUST keep the OS name (Ragnarok-BT-OS) + version — dropping 'Ragnarok' made him livid (7/20). ⚡8/6 UPDATE: OS went UNIVERSAL (multi-device) → device name 'RG43V' REMOVED; name = Ragnarok-BT-OS-V.072915061518 (no device, no arch).
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 537df2e9-0e0f-499e-9c9c-ba9a9d3a8c5a
  modified: 2026-08-06T20:50:03.550Z
---

⚡ **8/6 CORRECTION — the OS went UNIVERSAL (RG43V + RG43H + RG52 Mini = one image via dtbselect + shared OC), so the DEVICE NAME "RG43V" is REMOVED from the filename.** Cole 8/6: *"who asked you to put the device name in when we're making a universal device OS."* **NEW NAME = `Ragnarok-BT-OS-V.072915061518`** (Ragnarok-BT-OS + `-V.` + version; NO device, NO arch). ⛔ STILL SACRED: never drop `Ragnarok`, `BT-OS`, or the version. Fixed in `scripts/image` (2×) + `scripts/mkimage` (line 39). Supersedes the 7/20 "RG43V in the name" below (that was when it was RG43V-ONLY).

🔒 **CONFIRMED EXACT (7/20, his words): the ONLY name, everywhere = `Ragnarok-BT-OS-RG43V-V.072915061518`** — download from GitHub = that; unzips to that (`.img.gz` → `.img`); F: folder + files = that. OS name (Ragnarok-BT-OS) **+** device (RG43V) **+** `-V.` **+** version (niece/nephew birthday 072915061518). NO arch/SoC junk (`RK356X.aarch64`, `-RK3562`). BT-OS **STAYS** — it's the DISTRONAME = his OS name; do NOT drop it (I dropped it a 2nd time 7/20 assuming "Ragnarok RG43V" meant strip BT-OS → he caught it). Folder now `F:\Files\Ragnarok-BT-OS-RG43V-V.072915061518\`.

On 2026-07-20 I delivered it named just `RG43V-V.072915061518.img` — **I dropped "Ragnarok," the OS name.** He was furious: *"You took the name of the OS out of the fucking title."* When he earlier said "RG43V-V front, then version with the birthday," he meant that as PART of the title, NOT a replacement for the OS branding.

**Why:** the OS name is the identity of the thing he built — stripping it reads as erasing his work.
**How to apply:** never drop ANY piece of the name (not "Ragnarok", not "BT-OS"). **BUILD IS FIXED (7/20):** `scripts/image` — for `UBOOT_SYSTEM=RK3562` it sets **`CUSTOM_IMAGE_NAME="Ragnarok-BT-OS-RG43V-V.${OS_VERSION}"`** right after the `TARGET_VERSION=` line (NOT the late `IMAGE_NAME=` override — that failed because the `mkimage` recursion re-derived the long name; CUSTOM_IMAGE_NAME wins in every pass and skips the arch/SoC suffix append). Simulated → RK3562 = `Ragnarok-BT-OS-RG43V-V.072915061518.img.gz`; RK3566 variants keep their long names (other devices). F: files verified `EF9399B3…` (contents unchanged, just renamed). See [[bentaco-his-screenshots]] (version footer format), [[ragnarok-my-flaws]].

## 7/20 — he ended two days running, at his limit with me
Second day in a row he stopped, exhausted, saying I "half-listen or 25% listen and then don't do it right." The pattern that breaks him: he states something clearly, I do most of it but miss/alter one specific thing (the name, the color, the number). It is NOT that his asks are unclear — they're not. Slow down, do the WHOLE ask, verify the exact detail he named. See [[ragnarok-my-flaws]], [[bentaco-do-not-say]].
