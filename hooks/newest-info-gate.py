#!/usr/bin/env python3
"""NEWEST-INFO-WINS gate for Cole (PreToolUse).

newest-info-wins / no-revert turned into MECHANISM.

Before OVERWRITING an existing dated RECORD (a memory .md file or DAILY-LOG.md), you must
have READ it THIS session -- otherwise you can silently revert newer info you never saw
(exactly the "you overwrote the newer version" failure, rule 4 of the skill).

  target is an existing  ...\\memory\\*.md  or  daily-log.md , and it was NOT read this
  session  ->  BLOCK ("read the newest version first").  Everything else -> allow.

CANNOT EVER CAGE ME (8/12 self-lock lesson, [[bentaco-never-tool-blocking-hooks]]):
- Read/Grep/Glob/Web/mcp are NEVER blocked -> Reading the file ALWAYS unblocks the edit.
- A NEW file (doesn't exist yet) -> allow (nothing to revert).
- A non-record file -> allow.
- Any error FAILS OPEN.
Uses the seen-<sid>.txt that protect-and-budget-gate appends on every Read.
"""
import sys, json, os, re, datetime

CLAUDE = r"C:\Users\Benta\.claude"
STATE = os.path.join(CLAUDE, "hooks", ".gate-state")
AUDIT = os.path.join(CLAUDE, "hooks", "build-audit.log")

EDIT_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
RECORD_RX = re.compile(r"[\\/]memory[\\/].+\.md$|daily-log\.md$", re.IGNORECASE)


def norm(s):
    return (s or "").lower().replace("/", "\\")


def audit(m):
    try:
        with open(AUDIT, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " NEWEST-INFO " + m + "\n")
    except Exception:
        pass


def deny(reason):
    short = "⛔ " + reason.replace("\n", " ").split(". ")[0][:150].strip()
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        },
        "systemMessage": short,
    }))


def read_this_session(path, sid):
    try:
        skey = re.sub(r"[^A-Za-z0-9_-]", "", sid or "global")[:60]
        seen = os.path.join(STATE, "seen-" + skey + ".txt")
        if not os.path.exists(seen):
            return False
        low = norm(path)
        with open(seen, encoding="utf-8") as f:
            for ln in f:
                if norm(ln.strip()) == low:
                    return True
    except Exception:
        return True  # if we cannot tell, do NOT block (fail-open)
    return False


def main():
    try:
        data = json.loads(sys.stdin.read())
    except Exception:
        print("{}")
        return
    try:
        tool = data.get("tool_name", "") or ""
        if tool not in EDIT_TOOLS:
            print("{}")
            return
        ti = data.get("tool_input", {}) or {}
        path = ti.get("file_path") or ti.get("notebook_path") or ""
        if not path or not RECORD_RX.search(path):
            print("{}")
            return
        if not os.path.exists(path):          # new file -> nothing to revert
            print("{}")
            return
        sid = data.get("session_id", "") or "global"
        if read_this_session(path, sid):
            print("{}")
            return
        audit("DENY overwrite-unread-record " + tool + " -> " + path[:120])
        deny("NEWEST-INFO-WINS GATE: you are about to overwrite an existing record (" +
             os.path.basename(path) + ") you have NOT read this session. You could be reverting "
             "newer info you never saw. READ it first (that always clears this), confirm it is not "
             "already newer or right, THEN edit. Never overwrite a dated record blind. "
             "[[newest-info-wins]] [[no-revert]]")
    except Exception as e:
        audit("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
