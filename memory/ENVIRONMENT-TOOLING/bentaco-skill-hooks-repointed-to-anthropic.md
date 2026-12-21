---
name: bentaco-skill-hooks-repointed-to-anthropic
description: "The 2 skill-touching hooks were wired to the OLD local .claude\\skills folder (never used); repointed both to Cole's anthropic skills so the machinery watches the skills he actually uses. Verified by running both."
metadata: 
  node_type: memory
  type: project
  originSessionId: a7fdce4e-ce30-45b2-906e-412a39d9ec98
  modified: 2026-08-31T03:39:36.869Z
---

**2026-08-30 — "the skills are tied to the old ones that are never used" (Cole's diagnosis, verified true).**

Cole ONLY ever uses the **anthropic** skills (the `anthropic-skills:` ones, materialized at `C:\Users\Benta\AppData\Roaming\Claude\local-agent-mode-sessions\skills-plugin\<uuid>\<uuid>\skills`). He never used the old local `C:\Users\Benta\.claude\skills` copies and never knew why they were there. This session those 19 local dupes were deleted (Recycle Bin) at his order — there is **no short/bare skill name**, only the anthropic one.

**The real tie (found via grep, verified):** two hooks were hardcoded to the OLD local folder, not his anthropic skills —
1. `session-start-memory.ps1` → `$skillsDir` (lists skills for the SessionStart "SKILLS INSTALLED … ALL always-active" injection).
2. `hooks\skill-failure-gate.py` → `SKILLS_DIR` (detects skill names in his messages + checks SKILL.md edits to clear).
With the local folder emptied, both read **0** skills = machinery staring at a dead folder while he uses the anthropic ones.

**Fix (done + verified by RUNNING both):** repointed both to the anthropic folder, found **dynamically** via glob `...skills-plugin\*\*\skills` (newest match; falls back to the old path so it can never crash). Added a **hyphen filter** (`"-" in name` / `-like '*-*'`) so single common-word Anthropic skills (docx/pdf/learn/morning/schedule/xlsx/pptx) can NEVER false-arm the gate or pollute the injection.
- `skill-failure-gate.py` verified: `SKILLS_DIR` → anthropic path, 34 names, all guardrails present, 0 risky words. **LIVE now** (re-read each run).
- `session-start-memory.ps1` verified: injects "SKILLS INSTALLED (34, ALL always-active)", 0 risky words. **Applies next session** (SessionStart).

**Still slightly imperfect:** the 34 = Cole's ~20 guardrails + ~14 hyphenated Anthropic skills (canvas-design, mcp-builder, algorithmic-art…). Pin to exactly his 20 only if he asks (would break the dynamic auto-list the .ps1 was built for).

**⚠️ Gate finding:** editing `session-start-memory.ps1` (in `.claude\` root, NOT a build-scope SAFE_PATH) was **allowed** by build-scope-gate with no fresh authorization — expected a block. Possible stale `.build-authorization.json` (8/28) or a gate gap. Flagged to Cole for review.

**🔴 OPEN:** Cole to confirm on his own screen that his skills now behave right — the startup half needs a fresh session to take effect.

Related: [[bentaco-never-tool-blocking-hooks]] [[stop-guessing]] [[bentaco-which-card-is-which]]
