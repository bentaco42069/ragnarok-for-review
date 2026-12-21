# RAGNARÖK: Cole's Claude Code setup

These are the files Cole gave his developer: his Claude Code memory, hooks, skills and settings, plus the notes on his handheld OS. It also has the two fixes made since. Cole shared it so you can see what's been done and where you could help.

**Start with [OS-WORK-DONE.md](OS-WORK-DONE.md)** for the OS, then "The two things Cole asked to fix first" below for the Claude setup.

## Before you start

- **This is a copy from September 2026.** The live files are on Cole's PC and many have changed since. The two fixes and the OS change list are from December. If something here doesn't match what you see on his PC, his PC is right.
- **Passwords, logins and email addresses are blanked** and show as `[REMOVED]`. This was done by script, so some harmless words are blanked too. If you spot a real password, tell Cole.
- **Nothing in this repository runs anything.** Please don't change anything on Cole's PC or devices without asking him first.

## What's in here

| Folder | What it is |
|---|---|
| `memory/` | Claude's memory notes about his projects, sorted into topic folders. `MEMORY.md` is the index, and `DAILY-LOG.md` is the running work log. |
| `hooks/` | His Claude Code hook scripts (Python). They're guardrails: they block Claude from guessing, going off task, skipping research, and so on. |
| `skills/` | His custom skills (rules Claude should follow). |
| `settings/` | `settings.json` and `settings.local.json`, which wire up the hooks and permissions. |
| `hookify-1/`, `hookify-2/` | His hookify rule files. |
| `OS-WORK-DONE.md` | What's been done on the OS, and what's still open. |
| `RAGNAROK-OS-DEV-HANDOFF.md` | The full technical handoff for the OS, from September. The OS source code itself is not included. |
| `work-since-fiverr/` | The two fixes made since he shared the files. See below. |

## The two things Cole asked to fix first

### 1. "Claude doesn't follow my plans": done

`work-since-fiverr/plan-lock/plan-gate.py` is installed on Cole's PC and wired to five hook events in his `settings.json`. It's in place and tested.

How it works:
- Claude can't change anything until it has read the whole current plan file (`ragnarok-bible\CURRENT-PLAN.md`) in the current session. Compaction, a new session or a plan change all reset that.
- Edits are allowed only on paths listed under `ALLOWED:` in the plan, and never on paths under `OFF-LIMITS:`.
- In the terminal, look-only commands are always allowed. Anything else has to match a line under `COMMANDS:`.
- Claude writes a proposed plan to `CURRENT-PLAN-DRAFT.md`. It only becomes the live plan when Cole sends a message that says just **PLAN GO**. **PLAN OFF** switches the lock off.
- Claude can't edit the live plan, the lock script or the lock's state files.

Tested: `test_plan_gate.py` passes 59/59 here. On Cole's PC, the lock blocked a test edit in a fresh session that had no plan.

Known improvements, not done yet:
1. `COMMANDS` matches by prefix, so it should be changed to an exact match.
2. The draft plan should move to `.claude\plans\`. His other gate, `build-scope-gate.py`, already lets Claude write there.
3. Brackets inside quoted text can cause false blocks.

### 2. "Fix my memory": part 1 is ready, but hasn't run yet

`work-since-fiverr/memory-repair/` has the plan (`CURRENT-PLAN-DRAFT.md`) and the repair script (`fix-garbled.py`). It's waiting for Cole's PLAN GO.

- **The problem:** some notes were saved with the wrong text encoding, so `ö` shows up as `Ã¶` and so on. These scrambled letters are sometimes mixed with correct ones on the same line.
- **The fix:** the script repairs only the scrambled letter sequences, not whole files. It skips a file if any normal letter or number would change, and it won't save anything unless an identical backup already exists on his E: drive.
- **Tested** on a September copy of his notes: it repaired all 11 affected notes, and no other file changed.
- **Part 1 also includes** a full backup with SHA-256 checks, and fixing the wrong note counts in `MEMORY.md`.
- **Later parts:** the daily log (too big to read in one go), large OCR files and screenshots, and the notes that contain passwords.

## How the hooks fit together

- **`build-scope-gate.py`** blocks writes outside a short list of safe folders unless there's a recent `hooks\.build-authorization.json` with Cole's own words and a matching session ID.
- **`bake-and-save-gate.py`** requires `CURRENT-STATE.md` to be updated in the same turn as `DAILY-LOG.md`.
- **The plan lock** above runs alongside both of these. All three have to allow an action.

## Cole's standing rules

- Nothing gets built without Cole's GO. "Compiles" is not the same as "works".
- Don't turn off or work around his gates or connectors.
- Don't invent Norse. Every screen should show Norse and English side by side.
- `D:` (game card), `E:\roms` and `F:\roms` are protected. Save his work to `E:`.
