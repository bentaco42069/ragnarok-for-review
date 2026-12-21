---
name: bentaco-compaction-catchup-hook
description: "The post-compaction re-orient hole is CLOSED (2026-08-27). Before: after a compaction an instance could keep TALKING as if oriented WITHOUT re-reading DAILY-LOG — the PreToolUse mutation-block only catches file-CHANGES, so a talk-only/read-only turn slipped past (proven from session 3e6f4f08's transcript). Fix = new Stop hook catchup-stop-gate.py + research-gate flag-tightening. Registered in settings.json; ACTIVATES ON NEXT APP RESTART."
metadata:
  node_type: memory
  type: project
  originSessionId: 72fbcbc1-c616-418e-ac62-5831570fc0b5
  modified: 2026-08-28T02:06:42.446Z
---

# 🪝 Post-compaction re-orient gap — CLOSED (2026-08-27)

**The hole Cole hit:** after a compaction, an instance kept talking as if it still had the thread WITHOUT re-reading the log. PROVEN from the other instance's transcript (`3e6f4f08-*.jsonl`, line ~3713): right after its compaction its first action was to resume TALKING about its task, then ToolSearch/Glob/ListSkills — it NEVER re-read DAILY-LOG; Cole had to interrupt it. Root cause: the PreToolUse `research-gate.py` mutation-block only fires on FILE-CHANGES / impactful-Bash, so a **talk-only or read-only** turn slips past with nothing forcing a re-read.

## The fix (built + tested 9/9, real subprocess test — not code-read)
- **NEW `C:\Users\Benta\.claude\hooks\catchup-stop-gate.py`** (Stop hook, registered in settings.json after `actually-look-gate`). At turn END, if the `<sid>.needs-catchup` flag is still armed AND its source is `compact`, it **blocks ONCE** ("re-read DAILY-LOG + handoff"), then the `stop_hook_active` loop-guard releases it = FORCES the re-orient yet CANNOT cage the session ([[bentaco-never-tool-blocking-hooks]]). Fresh-session turns are NOT blocked (compact-scoped); fail-open on any error.
- **`research-gate.py` flag-clear TIGHTENED** — `is_catchup_read`→`catchup_kind`; a `compact` flag now clears ONLY on a real **DAILY-LOG** read (a stray memory read no longer dodges it); `startup` still clears on daily-log OR memory (fresh-session unchanged).
- Backups: `research-gate.py.bak-catchupharden-*`, `settings.json.bak-catchupstop-*`.

## ⏳ ONE external step (my part DONE)
**Cole resets the app once** so the new Stop hook registers (confirmed present in settings.json). The research-gate tightening is already LIVE (`.py` re-read each run). Until the reset, the mutation-block still enforces catch-up on any file change; the new turn-end talk-catcher goes live on the next app start.

⛔ Did NOT touch the proven-working hooks (PreCompact save, SessionStart catch-up, mutation-block) — purely additive. [[beat-the-memory-reset]] [[bentaco-never-tool-blocking-hooks]]
