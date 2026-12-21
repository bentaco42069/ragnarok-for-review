---
name: ragnarok-popups-root-cause
description: "THE reason his carousel pop-up wordmarks AND descriptions vanish after a flash — one wrong line in the autostart theme script. How to restore and how it's baked."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-28T02:44:32.572Z
---

The "pop-ups" he means = the big top-left **gold wordmark** on every carousel screen (`console/<slug>.png`), drawn by the **Artflix style** only: `options/backgrounds/artflix.xml` has `<image name="console"> pos 0.07 0.25` — `alekfull.xml` has NO console image, so under Alekfull there is NO pop-up. Separately, the left-side **description** is gated by `${homeinfo}` (the `systemview` subset: yes/no).

**ROOT CAUSE (2026-07-27):** the shipped autostart script `packages/rocknix/autostart/003-ragnarok-theme-once` ran, on first boot of every flash:
`setkey "subset.systemview" "Default Artflix"` — which is INVALID for the systemview subset (valid = yes/no, so descriptions hid) AND never set the style subset (so it defaulted to Alekfull → every pop-up wordmark gone). That is exactly his "I had them before the disk image, now they're gone."

**FIX (baked to source):** that script now does `setkey "subset.systemview" "yes"` + `setkey "subset.style" "Artflix"`. On a live device set both in `/storage/.config/emulationstation/es_settings.cfg` — STOP essway first (ES rewrites settings on shutdown), edit, START. Verify: `grep subset. es_settings.cfg` → systemview=yes, style=Artflix. Pop-ups return on ALL systems at once.

Pop-up wordmark see-through = `<opacity>` on that `<image name="console">` in artflix.xml (he wanted it see-through, not "solid as fuck"). Selected-**tile** see-through (highlight) is a different lever = `maxLogoOpacity` in `11/horizontal_details.xml`, which needs the `carousel-max-opacity` ES engine patch compiled in (build-only). See [[ragnarok-carousel-code-and-render-verify]] [[ragnarok-two-tone-gold-gloss-system]].
