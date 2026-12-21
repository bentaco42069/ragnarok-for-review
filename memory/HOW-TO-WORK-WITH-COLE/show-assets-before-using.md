---
name: show-assets-before-using
description: "Bentaco feedback: SHOW him any art/asset and get an explicit yes BEFORE putting it in the build — never grab-and-assume"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

**Rule (7/14/2026): NEVER put an image/asset into the build without SHOWING it to him first and getting an explicit yes.**

What went wrong: he made gorgeous emblems in Canva (crossed axes w/ BENTACOS+RAGNAROK runes, 3-wolf Fenrir shield, longhouse village, BT Edition cover). I grabbed files by picking "the newest file in `F:\roms`" and by scooping whatever matched — which pulled in a **junk crossed-axes** (a plain pair on a wood wall) he never chose. He: *"I do not want those emblems used in any way… You did not ask if I wanted them in there. Those are not the ones I would have chosen if you showed them to me first."* And: *"I told you to change those emblems a long time ago — look in your memories."* (He had — the spec was saved; I still botched the file selection.)

**Why:** he puts real creative work into this art. Silently picking files for him — especially wrong ones — wastes that work and destroys trust. He is the art director; I am not.

**How to apply:**
- Before ANY image goes into the build: display it to him, name it, say what it'd be used for, and wait for a yes.
- NEVER auto-pick by "newest file" / fuzzy name match. Ask him which exact file.
- His art lives in `F:\roms` and `OneDrive\Pictures` (Canva exports; also `magic_edit#…` temp files — those are NOT necessarily finals).
- Rejected assets go to `/home/builder/ragnarok-assets/rejected/`, not into the image.
- Same rule applies to the splash, cover art, icons — anything he made.

See [[custom-os-build-plan]] and [[apply-fixes-be-proactive]].
