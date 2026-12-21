#!/usr/bin/env python3
"""SEARCH-FIRST gate for Cole (PreToolUse) — enforces [[bentaco-dont-build-what-already-exists]].

THE failure it kills: Cole says a thing already exists / asks for something that's already built,
and instead of SEARCHING his files and extending it, I CREATE a new (wrong) one. A whole week and
5 days lost to this. Documentation alone did NOT stop it, so this GATES it.

MECHANISM: before CREATING a NEW build file (a code/build artifact that does not exist yet), a
SEARCH of his files (Grep/Glob) must have happened THIS session. Creating a new build file with
no search this session -> DENY with the exact instruction (grep E:/Files for an existing version;
if he said it exists, find+extend, never rebuild).

CANNOT EVER CAGE ME ([[bentaco-never-tool-blocking-hooks]]):
- Grep/Glob are NEVER gated and ALWAYS arm the flag -> recovery is one search away, always.
- Only NEW files (a file that already exists = an EDIT = allowed).
- Only build/code extensions; scratchpad, memory/, .claude/hooks, .gate-state, node_modules excluded.
- Any error FAILS OPEN (allow).
"""
import sys, json, os, re, datetime

STATE = r"C:\Users\Benta\.claude\hooks\.gate-state"
LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"
BUILD_RX = re.compile(r"\.(js|mjs|cjs|ts|tsx|jsx|py|sh|ps1|pl|rb|go|rs|c|cc|cpp|h|hpp|java|mcpb)$", re.I)
EXCLUDE_RX = re.compile(r"[\\/](scratchpad|memory|\.gate-state|tool-results|node_modules|\.t)[\\/]"
                        r"|[\\/]\.claude[\\/]hooks[\\/]", re.I)
SEARCH_TOOLS = {"Grep", "Glob"}


def log(m):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " SEARCH-FIRST " + m + "\n")
    except Exception:
        pass


def flagfile(sid):
    return os.path.join(STATE, "searched-" + re.sub(r"[^A-Za-z0-9_-]", "", sid or "global")[:60] + ".txt")


def deny(reason):
    print(json.dumps({
        "hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                               "permissionDecisionReason": reason},
        "systemMessage": "⛔ SEARCH-FIRST GATE — search his files for an existing version before "
                         "building new; if he said it exists, find + extend it. [dont-build-what-already-exists]",
    }))


def main():
    try:
        data = json.loads(sys.stdin.read())
    except Exception:
        print("{}")
        return
    try:
        tool = data.get("tool_name", "") or ""
        sid = data.get("session_id", "") or "global"
        try:
            os.makedirs(STATE, exist_ok=True)
        except Exception:
            pass
        # A search arms the flag for the rest of the session -> creating is unblocked.
        if tool in SEARCH_TOOLS:
            try:
                with open(flagfile(sid), "w") as f:
                    f.write("1")
            except Exception:
                pass
            print("{}")
            return
        if tool == "Write":
            path = (data.get("tool_input", {}) or {}).get("file_path", "") or ""
            if (not path) or (not BUILD_RX.search(path)) or EXCLUDE_RX.search(path):
                print("{}")
                return
            if os.path.exists(path):          # editing an existing file is NOT "building new"
                print("{}")
                return
            if os.path.exists(flagfile(sid)):  # a search already happened this session
                print("{}")
                return
            log("DENY new-build-no-search :: " + path[:120])
            deny("SEARCH-FIRST GATE: you are CREATING a NEW build file (" + os.path.basename(path) +
                 ") but have run NO search of his files this session. Cole's #1 rule after a week "
                 "lost to it: before building ANYTHING new, grep his archives (E:/Files, the install "
                 "dirs, the memories) for a version that may already exist -- and if he said 'it "
                 "exists / we already built it / add to the one there', go FIND and EXTEND that, "
                 "never rebuild. Run a Grep/Glob over his files first (that clears this), then retry.")
            return
        print("{}")
    except Exception as e:
        log("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
