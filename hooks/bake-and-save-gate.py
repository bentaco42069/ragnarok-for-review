#!/usr/bin/env python3
"""BAKE-AND-SAVE gate for Cole (Stop event).

bake-and-save skill turned into MECHANISM.

Cole's rule: the moment a change WORKS, make it permanent in ALL the places so a reboot
or a new session can never lose it -- bake it into the shippable source, save a memory
file, and add a line to DAILY-LOG.md. He should never have to tell me to save my work.

WHAT THIS ENFORCES (deliberately narrow, so it NEVER nags on ordinary mid-work edits):
Fires ONLY when ALL THREE are true in the same turn:
  1. the last message CLAIMS the work is done/fixed/working/built/shipped/baked, AND
  2. this turn actually EDITED real work files (not .claude / scratchpad / temp), AND
  3. this turn saved NOTHING to memory/ or DAILY-LOG.md.
Then it blocks once and says: record it before you finish. Any other shape -> allow.

SAFETY (8/12 self-lock lesson, [[bentaco-never-tool-blocking-hooks]]):
- stop_hook_active loop guard: NEVER blocks twice in a row -> the session can never brick.
- Any error FAILS OPEN.
- Reads the transcript read-only; writes nothing.
"""
import sys, json, os, re, datetime

LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"

# Editing these is not "his work to persist" -- our own plumbing / scratch / temp.
NONWORK_RX = re.compile(
    r"[\\/]\.claude[\\/]|[\\/]scratchpad[\\/]|[\\/]Temp[\\/]claude[\\/]", re.IGNORECASE)
# A real save = writing into a memory folder or the daily log.
SAVE_RX = re.compile(r"[\\/]memory[\\/]|daily-log\.md", re.IGNORECASE)
# A claim that the work is finished (paired with real edits + no save = the bake moment).
CLAIM_RX = re.compile(
    r"\b(?:it'?s |that'?s |now )?(?:done|fixed|working|complete|built|shipped|baked|finished)\b"
    r"|\bworks now\b|\bit works\b", re.IGNORECASE)
EDIT_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def log(m):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " BAKE-SAVE " + m + "\n")
    except Exception:
        pass


def extract(m):
    if not m:
        return ""
    if isinstance(m, str):
        return m
    if isinstance(m, list):
        return " ".join(b.get("text", "") for b in m if isinstance(b, dict) and b.get("type") == "text")
    if isinstance(m, dict):
        c = m.get("content", m.get("text", ""))
        if isinstance(c, str):
            return c
        if isinstance(c, list):
            return " ".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
    return ""


def turn_edits(path):
    """(work_edits, saved) from the tool_use since the last user message. Read-only."""
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()
    except Exception:
        return [], False
    objs = []
    last_user = -1
    for i, ln in enumerate(lines):
        ln = ln.strip()
        if not ln:
            objs.append(None)
            continue
        try:
            o = json.loads(ln)
        except Exception:
            objs.append(None)
            continue
        objs.append(o)
        msg = o.get("message") if isinstance(o, dict) else None
        if isinstance(msg, dict) and msg.get("role") == "user":
            last_user = i
    work = []
    saved = False
    for o in (objs[last_user + 1:] if last_user >= 0 else objs):
        if not isinstance(o, dict):
            continue
        msg = o.get("message")
        if not isinstance(msg, dict):
            continue
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for b in content:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in EDIT_TOOLS:
                inp = b.get("input", {}) or {}
                fp = inp.get("file_path") or inp.get("notebook_path") or ""
                if not fp:
                    continue
                if SAVE_RX.search(fp):
                    saved = True
                elif not NONWORK_RX.search(fp):
                    work.append(fp)
    return work, saved


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        print("{}")
        return
    try:
        if data.get("stop_hook_active"):
            print("{}")
            return
        text = extract(data.get("last_assistant_message")) or ""
        if not CLAIM_RX.search(text):
            print("{}")
            return
        tp = data.get("transcript_path")
        if not tp:
            print("{}")
            return
        work, saved = turn_edits(tp)
        if work and not saved:
            log("BLOCK claim+work+no-save n=" + str(len(work)))
            print(json.dumps({"decision": "block",
                  "systemMessage": "⛔ BAKE-AND-SAVE GATE -- it works but nothing was saved; "
                  "writing it to memory + DAILY-LOG before I finish. [bake-and-save]",
                  "reason":
                  "BAKE-AND-SAVE GATE: you called it done and edited " + str(len(work)) +
                  " real work file(s) (e.g. " + os.path.basename(work[0]) + ") but saved NOTHING to "
                  "memory/ or DAILY-LOG.md this turn. Cole's rule: the instant it works, make it "
                  "permanent so a reboot or new session can't lose it -- bake it into the shippable "
                  "source, write/update a memory file, and add a dated line to DAILY-LOG.md. Do that "
                  "now, then finish."}))
            return
        print("{}")
    except Exception as e:
        log("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
