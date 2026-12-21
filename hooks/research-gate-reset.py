#!/usr/bin/env python3
"""Reset the research-first gate at the start of each user turn.

UserPromptSubmit hook. Clears this session's "research done" flag so that the
research-gate.py PreToolUse hook forces a fresh look/research step before any
file modification happens in the new turn.
"""
import sys
import json
import os

STATE_DIR = r"C:\Users\Benta\.claude\hooks\.gate-state"


def main():
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        data = {}
    sid = data.get("session_id", "") or "global"
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        ff = os.path.join(STATE_DIR, sid + ".ok")
        if os.path.exists(ff):
            os.remove(ff)
        # proof-of-life log
        with open(r"C:\Users\Benta\.claude\hooks\stop-gate.log", "a", encoding="utf-8") as lf:
            lf.write(__import__("datetime").datetime.now().isoformat() + " RESET turn (research-gate armed) sid=" + sid + "\n")
    except Exception:
        pass
    print("{}")


if __name__ == "__main__":
    main()
