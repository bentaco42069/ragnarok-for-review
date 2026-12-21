---
name: bentaco-hookify-enforceable-fix
description: "8/27 — WHY Cole's hookify rules never enforced (all action:warn + one silently dropped by encoding) and the fix that made all 8 enforceable + un-brickable. Read before touching the hookify engine or his .claude\\.claude\\hookify.*.local.md rules."
metadata: 
  node_type: memory
  type: project
  originSessionId: 3e6f4f08-b330-42fc-a8ea-353c283e1978
  modified: 2026-08-27T22:53:27.814Z
---

# 8/27 — COLE'S HOOKIFY RULES: made ENFORCEABLE (block) + un-brickable

## Root cause (why "my hooks never stop you")
His 8 rules live in `C:\Users\Benta\.claude\.claude\hookify.*.local.md`. TWO reasons they didn't enforce:
1. **Every rule was `action: warn`** — warn only prints a systemMessage and ALLOWS the stop. Zero enforcement. (The block-capable enforcer was only the semantic Stop JUDGE prompt.)
2. **`respect-cole-speak-properly` NEVER LOADED** — the hookify config_loader opened rule files with the platform default codec (cp1252 on Windows); that file had byte 0x9d → UnicodeDecodeError → `load_rule_file` returned None → the whole rule was silently dropped. Dead the entire time.

## The fix (all tested LIVE on the real engine, 8/27)
Engine dir: `C:\Users\Benta\.claude\plugins\cache\claude-plugins-official\hookify\36b00173da51\`
1. **Loop guard** added to `hooks/stop.py`: at top of main, `if input_data.get('stop_hook_active'): print("{}"); return`. Without it, an always-matching (`pattern: .*` on empty `reason`) block rule blocks EVERY stop forever = hard-lock. With it: block ONCE (enforce), release on the retry. ⛔ MANDATORY before any hookify Stop rule is `block` — prevents the 8/12 self-lock. [[bentaco-never-tool-blocking-hooks]]
2. **Encoding fix** in `core/config_loader.py`: `open(fp,'r')` → `open(fp,'r',encoding='utf-8',errors='replace')` so EVERY rule loads regardless of smart-quotes/emoji/stray bytes. (All 8 load now.)
3. **Flipped all 8 rules `warn` → `block`** (they now enforce).
4. **Trimmed the 3 long messages to one-liners** (Cole: "all 8 always pop up, just not very long"): never-offer-forbidden 319→155, research-first 446→115, stop-selfcheck 783→142. Kept the 5 short. Normal-stop popup = 6 short lines (~882 chars), not a wall.

## Proof it works (empirical, his live system)
- Fire-test: `stop_hook_active=false` → `{"decision":"block"}` (enforces); `stop_hook_active=true` → `{}` (guard releases). VERDICT SAFE.
- Then the LIVE hookify Stop hook actually blocked a real turn with the 6 short rules = enforcement confirmed on his machine.

## How rules work (so I don't break them)
- Loader globs `.claude/hookify.*.local.md` relative to cwd (`C:\Users\Benta\.claude`) → reads `C:\Users\Benta\.claude\.claude\`.
- Frontmatter: `name / enabled / event(stop|prompt|bash|file|all) / action(warn|block)` + `conditions:` list (`field`/`operator`/`pattern`). His use `field: reason, operator: regex_match, pattern: .*` = always match (reason empty on Stop, `.*` matches empty).
- Engine (`core/rule_engine.py`): any matching `block` rule → Stop returns `{"decision":"block","reason":<combined msgs>}`; PreToolUse → `permissionDecision: deny`; other events (prompt) → just systemMessage (can't hard-block a prompt).
- ⛔ Auto-updates are OFF so these plugin-cache edits persist. If hookify is ever reinstalled, RE-APPLY the loop guard (stop.py) + utf-8 encoding (config_loader.py) or block rules brick / rules silently drop again.
