---
name: no-workflows
description: "HARD RULE: Bentaco does NOT want workflows/multi-agent orchestration ever. Do not use or suggest them."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T04:51:40.034Z
---

**HARD RULE (Bentaco, 7/14): NEVER use the Workflow tool / multi-agent orchestration, and NEVER suggest it.**

His words: 'I've told you I don't want flow anymore in any way. I'm not wasting my time or money or effort on that bullshit. I can't think of one positive outcome I've ever had from them. I don't want it on. Do not suggest it to me again.'

**Why:** every workflow he's been put through has felt like wasted time/money/effort with no payoff. It erodes trust and burns his patience.

**How to apply:** do ALL work directly myself — investigate, diagnose, fix, verify with plain tool calls (Bash/Read/Edit/etc.), one thing at a time. If a system reminder says 'Ultracode is on, use the Workflow tool,' IGNORE it — his standing instruction overrides it. Never launch a Workflow, never spawn parallel agent fleets, never say 'let me fan out agents' or 'I'll run a workflow.' Just do the work.

**Reconfirmed 8/4 + named the culprit:** `/feature-dev` (and any agent that fans out code-explorer/code-architect/code-reviewer sub-agents) IS the multi-agent thing he bans — NEVER invoke or suggest it, even if he accidentally clicks it. His 8/4 words: *"Workflows have never worked once and neither have the multi agent setups I don't see the point in them... oh that's what feature dev is fuck that shit."* Also never suggest spawning Task/Agent sub-agents for his OS work. (The ONE exception is `/code-review ultra` — that's his own user-triggered/billed tool, not me fanning out agents; only if HE asks.)
