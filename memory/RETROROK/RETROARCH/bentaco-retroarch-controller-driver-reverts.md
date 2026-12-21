---
name: bentaco-retroarch-controller-driver-reverts
description: "OPEN (captured 8/14) — RetroArch on PC keeps reverting its controller input driver to the non-SDL2 one, which is the ONLY driver the controller works on. Lock it so it stops flipping. Fix when I next work RetroArch."
metadata: 
  node_type: memory
  type: project
  originSessionId: 91b8ceaa-b0f9-43cf-8c4d-c7477e4770b1
  modified: 2026-08-14T18:55:59.994Z
---

Cole reported 8/14 (mid-task, told me to CAPTURE not switch — "don't stop what you're doing, just add it into it and get it fixed when you move on to RetroArch"):

**His words:** "the controller driver on RetroArch keeps reverting to the non-SD[L]2 one, which is the only one it works on it seems like."

**What that means:** the controller only works on the **non-SDL2** input driver (likely `dinput` or `xinput` — CONFIRM live, don't guess). RetroArch keeps changing/reverting the `input_joypad_driver` setting, so it flips off the working driver. He wants it **locked to the driver that works** so it stops reverting.

**Prime suspect (still a guess until proven — RESEARCH before touching):** this is almost certainly the SAME RetroBat revert root cause behind every other PC revert — **RetroBat regenerates the live `retroarch.cfg` from a TEMPLATE on launch**, so a setting changed only in the live cfg gets wiped. Fix = set `input_joypad_driver` (to the value that actually works) in the **TEMPLATE**, not just live. See [[bentaco-pc-gamemode-vrr-allm-build]] (same template-regen root cause) and [[no-revert]].

**When I work it:** (1) SSH/read live to confirm which driver the controller currently works on + what RetroArch reverts it to; (2) find the RetroBat template that regens retroarch.cfg; (3) set the working driver there; (4) launch, confirm it STAYS + controller works (his eyes / mine — not "done" until run); (5) bake + verify permanence. This is a DIFFERENT bug from the ES connect-spam fix [[bentaco-pc-controller-connect-spam-fix]] (that was ES re-init'ing the SDL joystick subsystem; this is RetroArch's own driver setting).
