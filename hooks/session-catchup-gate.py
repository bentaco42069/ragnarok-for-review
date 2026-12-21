#!/usr/bin/env python3
"""SessionStart CATCH-UP gate for Cole's Claude Code (every instance).

Cole's rule (2026-08-16): "When I come back after a day because I went to sleep and
I started a new session, it should be gated in that you research everything about
everything we've been doing so you're knowledgeable about what the fuck is going on."

On a FRESH session (startup / resume / clear) this writes a per-session
'<sid>.needs-catchup' flag. research-gate.py then HARD-BLOCKS any file-modifying or
system-changing action until Claude has actually caught up on the current state --
i.e. Read DAILY-LOG.md or any file under the memory/ folder. Reading is NEVER gated,
so recovery is always available and this can never cage the tools
([[bentaco-never-tool-blocking-hooks]]).

2026-08-17 CORRECTION (Cole): compaction IS gated now. The old note said "the state
carries over, so a re-catchup would just be noise" -- that was wrong in practice. A
compaction is exactly the moment I lose the thread and keep talking as if I still have
it. His words: "the moment you start telling me something and you don't know what you're
talking about, go figure out what you're talking about... so I'm not talking to a partner
working on a program with me who doesn't know what's going on."
So this now ALSO runs on PostCompact and re-arms the flag. Reading is still never gated,
so clearing it costs one Read. [[beat-the-memory-reset]]
"""
import sys
import json
import os
import datetime

STATE_DIR = r"C:\Users\Benta\.claude\hooks\.gate-state"
LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " CATCHUP-GATE " + msg + "\n")
    except Exception:
        pass


LOADER = r"C:\Users\Benta\.claude\session-start-memory.ps1"


def always_on_rules():
    """Pull the ALWAYS-ON RULES digest LIVE out of the session loader.

    Compaction can drop the rules that were injected at session start, leaving me
    operating without them - the skills would then be 'interfered with' by a compaction
    (Cole 8/17). Re-injecting them here restores them. Read from the loader rather than
    duplicated here so there is ONE source of truth and the two can never drift.
    """
    try:
        import re as _re
        s = open(LOADER, encoding="utf-8", errors="replace").read()
        for b in _re.findall(r"@[\"']\s*\r?\n(.*?)\r?\n[\"']@", s, _re.S):
            if "ALWAYS-ON RULES" in b:
                return "\n--- YOUR ALWAYS-ON RULES (re-injected after compaction) ---\n" + b.strip()
    except Exception as e:
        log("rules-reinject-err " + repr(e))
    return ("\n(Could not re-read the always-on rules digest -- Read "
            "C:\\Users\\Benta\\.claude\\session-start-memory.ps1 and re-orient yourself.)")


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    sid = data.get("session_id", "") or "global"
    event = data.get("hook_event_name", "") or "SessionStart"
    source = data.get("source", "") or ("compact" if event == "PostCompact" else "startup")

    # NOTE: compaction is NO LONGER skipped (2026-08-17). Losing the thread mid-session
    # and carrying on is the exact failure Cole called out. Re-arming is idempotent.

    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        flag = os.path.join(STATE_DIR, sid + ".needs-catchup")
        tmp = flag + ".tmp"
        with open(tmp, "w") as f:
            f.write(source)
        os.replace(tmp, flag)
        log("armed needs-catchup sid=" + sid + " source=" + source)
    except Exception as e:
        log("arm-err " + repr(e))

    # Belt-and-suspenders: also nudge it into context. The real force is the gate.
    # note  -> systemMessage: SHORT, shown to Cole on screen ("<hook> hook note").
    # reason-> additionalContext: the FULL rules, model-only (invisible to Cole).
    if source == "compact":
        note = ("\U0001F504 MEMORY-RESET GATE fired (compaction) -- re-reading your logs "
                "before I touch anything. [beat-the-memory-reset]")
        reason = ("CONTEXT WAS JUST COMPACTED -- CATCH-UP GATE RE-ARMED. You may have lost the "
                  "thread of what you and Cole are mid-way through. Do NOT keep talking as if you "
                  "still have it. Before you change or build anything, Read DAILY-LOG.md and the "
                  "relevant current-state memories and re-orient. Reading is never blocked.\n"
                  + always_on_rules())
    else:
        note = ("\U0001F504 CATCH-UP GATE armed (new session) -- reading your logs first "
                "so I know what we're mid-way through. [beat-the-memory-reset]")
        reason = ("NEW SESSION -- CATCH-UP GATE ARMED. Before you change or build anything, "
                  "RESEARCH the current state: Read DAILY-LOG.md and the relevant current-state "
                  "memories so you know what we are mid-way through. Mutating/system-changing "
                  "tools are BLOCKED until you do (reading is never blocked).")
    print(json.dumps({
        "systemMessage": note,
        "hookSpecificOutput": {
            "hookEventName": event,
            "additionalContext": reason,
        }
    }))


if __name__ == "__main__":
    main()
