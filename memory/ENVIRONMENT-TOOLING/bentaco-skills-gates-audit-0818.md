---
name: bentaco-skills-gates-audit-0818
description: "8/18 EXHAUSTIVE audit of every skill + gate after the forced-update/reinstall scare. Proves NOTHING was lost, all gates fire, and records the new bake-and-save gate. Read when Cole worries his skills/gates got dropped or aren't enforcing."
metadata: 
  node_type: memory
  type: reference
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-18T20:13:02.056Z
---

# Skills + Gates — exhaustive audit, 2026-08-18

Cole feared the uninstall/reinstall (to downgrade off the forced update) dropped his skill/gate work ("there should be ~18, only 12 now"). Audited from the SYSTEM, not memory.

## Verified (evidence)
- **19/19 SKILL.md files intact** in `C:\Users\Benta\.claude\skills\` — none empty/truncated, all have name+description frontmatter + body (2.5KB–18KB).
- **12 gate files, all present + wired in settings.json + compile** under `C:\Program Files\Python312\python3.exe` (Python 3.12.10).
- **Every gate FIRES correctly** — proven by two harnesses: `hooks/.t/test_all_gates.py` (protect-paths, sub-agent block, self-lock recovery, hollow-claim, skill-stop, fail-open) + `scratchpad/audit_gates2.py` = **18/18** (no-hedge, research-loop, safety-guard, build-scope, audit, skill-failure, budget cap with a real command). Plus 4 seen firing LIVE (catch-up gate, audit-gate, safety-guard, hollow-claim).
- **Nothing was lost.** Live 12 gates == desktop backup == E:\ snapshot == the COMPLETE local transcript history of every session. The "missing" names were OLD names renamed/merged: `model-budget-gate`→`protect-and-budget`, `hollow-build-gate`→`hollow-claim`, `bash-guard`→`safety-guard`. The "18" = ~18 distinct CHECKS spread across 12 files (protect-and-budget alone = protected-paths + no-sub-agents + per-turn-cap; build-scope = build-auth + 8-entry forever-ban list; safety = 3 threat classes).

## The 12 gates → skills they enforce
research-gate/catch-up→know-the-system+beat-memory-reset · research-gate-reset→(supports) · research-loop-gate→research-loop-until-solved · hollow-claim-gate→no-hollow-builds · no-hedge-stop→stop-guessing+stop-assuming · safety-guard→(game drives/disk/shutdown) · build-scope-gate→stay-in-scope+no-forbidden-builds · protect-and-budget-gate→leave-what-works+no-revert+conserve-models · audit-gate→(full-audit mandate) · session-catchup-gate→beat-memory-reset · skill-stop-gate→stay-on-task+no-deferral · skill-failure-gate→(meta: "a skill failed"→pause+fix)

## NEW 8/18: bake-and-save-gate.py (Stop, wired)
Built + tested (`scratchpad/test_bake_save.py` = 9/9). Fires ONLY when: last message CLAIMS done/fixed/working AND this turn edited real work files (not .claude/scratchpad/temp) AND saved NOTHING to memory/ or DAILY-LOG.md. Loop-guarded (stop_hook_active→allow) + fail-open → cannot self-lock. Wired into Stop hooks in settings.json; JSON re-validated; no regression.

## Un-gateable by design (honest)
- **actually-look-at-the-data** — a hook cannot verify I truly READ a value. Behavioral. (The one Cole was told can't be gated.)
- **capability skills** (diagnose-his-system, kernel-dtb-ddr-boot, master-the-build, master-debugger) — expertise/reference, no ACTION to block; enforced by being loaded every session via `session-start-memory.ps1` (ALWAYS-ON RULES injection).
- **newest-info-wins, know-my-os-identity** — partly covered (no-revert/protect; stop-guessing). Clean dedicated gates being added carefully; forcing fragile ones risks the false-positive self-lock Cole forbade.

## Reproduce
`& 'C:\Program Files\Python312\python3.exe' 'C:\Users\Benta\.claude\hooks\.t\test_all_gates.py'` and the two scratchpad tests. See [[stop-gate-nonbypassable-enforcement]] [[bentaco-never-tool-blocking-hooks]] [[bentaco-never-loosen-his-gates]].
