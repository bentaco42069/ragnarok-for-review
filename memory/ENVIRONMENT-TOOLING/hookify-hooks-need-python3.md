---
name: hookify-hooks-need-python3
description: "Why Cole's hookify skills/hooks never enforced anything: python3 was NOT installed (Windows stub) so every hookify hook silently failed. Fixed 8/9 + built enforcement rules. Needs Claude Code restart to activate."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 5d066f41-8ead-4477-8b50-197229d56d31
  modified: 2026-08-09T06:11:06.479Z
---

# Cole's hooks never fired because python3 wasn't installed (fixed 8/9)

**Root cause (tested, not guessed):** the hookify plugin runs every hook as `python3 <script>`. On his PC `python3` resolved to the Windows App-Execution-Alias STUB at `%LOCALAPPDATA%\Microsoft\WindowsApps\python3` which just prints "Python was not found". So EVERY hookify hook (PreToolUse/PostToolUse/Stop/UserPromptSubmit) silently failed -> none of his skills/rules ever executed. His skills were fine; nothing was running them.

## Fix applied 8/9
- Installed **Python 3.12** machine-scope -> `C:\Program Files\Python312\python.exe` (winget Python.Python.3.12, PrependPath). PATH now has `C:\Program Files\Python312\` BEFORE `...\WindowsApps`, so a `python3.exe` there wins over the stub.
- Created **`C:\Program Files\Python312\python3.exe`** (copy of python.exe) so bare `python3` resolves to real Python.
- ⚠️ **Requires a Claude Code RESTART** to take effect: the hook subprocess inherits Claude Code's PATH, which is fixed at launch. A session started before the Python install still can't find python3. Restart once -> hooks live permanently.
- ✅ **CONFIRMED LIVE 8/9** after Cole restarted: `python3 --version` = 3.12.10 (`/c/Program Files/Python312/python3`); both the UserPromptSubmit and Stop hookify hooks fire via bare `python3`; the research-first rule loads at 6208 chars (full dictionary of guess/speculate/pontificate/hedge synonyms). Skills are ENFORCED, not suggestions.

## The enforcement rules (his "make skills work as hooks" ask)
Hookify reads `.claude/hookify.*.local.md` relative to CWD. CWD = `C:\Users\Benta\.claude`, so rules live at **`C:\Users\Benta\.claude\.claude\hookify.*.local.md`**. Created:
- `hookify.research-first.local.md` — event `prompt`, injects his full anti-speculation rules + exhaustive banned-word list + do-what-asked/look-at-data/no-revert/newest-wins/bake-save, EVERY prompt.
- `hookify.stop-selfcheck.local.md` — event `stop`, self-check before ending a turn.
- 🔑 **Must use explicit `conditions:` with the RIGHT field** — the engine (`core/rule_engine.py::_extract_field`) reads `user_prompt` for prompt events and `reason`/`transcript` for stop events. The simple `pattern:` format auto-uses `field=content`, which does NOT exist for prompt/stop events -> never matches. Use `conditions: - field: user_prompt` (prompt) / `field: reason` (stop), operator regex_match, pattern `.*`.
- Keep rule text ASCII (config_loader can read the file as cp1252 -> em-dash/emoji mojibake in the injected message). Both tested firing clean via python3.exe.

To add hooks that block tools: event `bash` field `command`, or event `file` field `new_string`/`file_path`, action `block`. See the hookify:writing-rules skill.

Related: [[research-not-speculate]] [[stop-guessing]] [[windows-silent-elevation]]
