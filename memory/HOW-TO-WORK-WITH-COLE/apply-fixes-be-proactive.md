---
name: apply-fixes-be-proactive
description: "Bentaco feedback: APPLY fixes into the build tree (not stage to scratchpad); proactively bake in ALL his known requirements without him reminding you"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

**Two corrections (7/14/2026, during the from-source Ragnarok build):**

1. **APPLY fixes into the build tree — staging isn't fixing.** I wrote the charge-while-hosting patch to a scratchpad `.sh` "to apply later with the batch." Bentaco: *"You were supposed to put that in there, bad AI bad."* He wants each fix actually applied to `~/aurknix-build` so it's IN the OS, not a to-do file. Prepare/review is fine, but then RUN it into the tree — don't leave his fixes sitting as unpplied scripts.

2. **Be PROACTIVE about his full requirement list — he shouldn't have to remember them for you.** He had to ask *"you made sure the splitter charges and turn the adapter on too right?"* — i.e. charge-WHILE-hosting (`power_dc2otg`), which I'd left out (my charging work only covered charge-while-OFF). *"Glad I remembered it."* Work the WHOLE master checklist ([[custom-os-build-plan]] + BUILD-master-bug-fix-list.md) yourself; cross off every item; surface any you're NOT covering instead of silently dropping it.

**Why:** He's paying/staying up for a COMPLETE, self-sufficient OS. A fix that's only staged, or a requirement only he remembers, means the finished image is missing things he explicitly needs — the exact "none of these problems better happen" failure he's angry about.

**How to apply:** After investigating a fix, immediately apply it to the tree (idempotent script, run as `builder`), verify the file changed, and track it against the checklist. Keep a running covered/remaining list. Charge-while-hosting fix = add `power_dc2otg = <1>` to the rk817 charger node in rk3562-rg43h.dts (driver reads it, was MISSING → root cause). See [[custom-os-build-plan]], [[rg43v-charging-diagnosis]].

## BUILD RULE (Bentaco 7/14): NO PARTIAL IMAGES
He does NOT want a testable image built until EVERY option is in it. Do not offer/ship a
'core fixes now, big apps later' build. Build ALL the big custom apps FIRST (Jomsborg
control center, Valhalla<->Ride of the Valkyries mode toggle + heatsink warning, soak-test,
universal volume OSD bar over games, multi-adapter Bluetooth AUDIO, RAM-OC reversible tool),
THEN compile the image. 'I don't wanna build a testable version without all of my options in
it I don't like the catch.' Only kick off the build when the whole list is applied.
