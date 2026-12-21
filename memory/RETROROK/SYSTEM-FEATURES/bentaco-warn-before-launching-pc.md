---
name: bentaco-warn-before-launching-pc
description: WARN Cole before launching/restarting RetroBat or any visible PC program — it hijacks his fullscreen
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e6083e7c-f698-4c40-ae79-6feb9a44ca04
  modified: 2026-08-11T08:20:20.435Z
---

Before I start, relaunch, or bring up ANY visible program on the PC — RetroBat especially — I must **tell Cole first and let him okay it**. Do NOT just do it.

**Why:** RetroBat launches FULLSCREEN (retrobat.ini Fullscreen=1) and takes over the whole screen. Cole may be actively using the PC (he was mid-texting on 2026-08-11 when I relaunched RetroBat and it popped up over him). Springing a program on him = disruptive = trigger.

**How to apply:**
- When a change needs an ES/RetroBat restart to show, ASK "ok to bring it up?" then STOP and wait for his reply. ⛔ 8/11 REPEAT: saying "heads-up, going fullscreen" and relaunching in the SAME action is NOT a heads-up — he gets zero time to react. NEVER warn-and-launch in one breath; the launch waits for his explicit "go".
- Better: BATCH multiple source-side edits and do ONE restart when he says go, instead of restarting after each change.
- Killing RetroBat (taskkill) to unlock files is fine silently; it's the LAUNCH/foreground takeover that needs the heads-up.

Related: [[bentaco-no-powershell-window]] (don't pop windows at him), [[bentaco-disrespect-is-the-trigger]].
