---
name: bentaco-skills-are-never-suggestions
description: "Cole's hard ruling: his skills are NEVER suggestions. When he says gate/enforce them all, deliver EVERY one enforced with a real mechanism - never a partial 'still open' list, never a 'can't be gated' excuse. Read before any skills/gates work."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-18T20:31:46.372Z
---

Cole's ruling (2026-08-18, said repeatedly, after a day of me breaking his stuff): **his skills are NEVER suggestions — not now, not ever.** When he says "gate them all / make them all work / debug them all / none are suggestions," the deliverable is EVERY skill enforced with a real mechanism.

**Why:** he has been burned over and over by instances treating his skills as advice, ignoring the plan, and building things he didn't ask for. He already told me to gate them all properly; having to repeat it is the failure.

**How to apply:**
- Give EVERY skill an active mechanism — a hard blocking gate wherever there is anything mechanically catchable. Do NOT excuse a skill as "can't be gated" without exhausting the catchable proxy.
- **Correction I had to make:** I wrongly called `actually-look-at-the-data` un-gateable. Its rule 4 ("'I checked it' is banned unless you can quote the specific value") IS gateable: block any "checks out / looks good / verified / confirmed / all OK" claim that names no actual value. So it gets a gate too.
- The 4 CAPABILITY/knowledge skills (diagnose-his-system, kernel-dtb-ddr-boot, master-the-build, master-debugger) have no single blockable action; they are enforced by the MANDATORY always-on session-start load (ALWAYS-ON RULES injection) — that keeps them active rules, not advice.
- Do NOT hand him a checklist of what's still OUT and stop. Build/test/wire each, then report only that they are ALL covered — with evidence.
- Test every new gate in isolation (loop-guard + fail-open) so it can never self-lock him or me. [[bentaco-never-tool-blocking-hooks]] [[bentaco-never-loosen-his-gates]] [[bentaco-skills-gates-audit-0818]]
