#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUDIT-GATE - Cole's non-bypassable full-audit rule.

UserPromptSubmit hook. If the user's message contains the word "audit"
(audit / audits / audited / auditing), inject the mandatory full-audit protocol
as additionalContext so that EVERY audit is exhaustive and enumerated FROM THE
SYSTEM - never a partial / "the main ones" / from-memory semi-audit.

Non-bypassable: the harness runs this on every user turn before the assistant
sees the prompt; the injected context is always present and cannot be skipped.
Matches the existing gate pattern (research-gate-reset.py / no-hedge-stop.py).
Idempotent, fail-soft. Loaded live via the settings file-watcher (no restart).
"""
import sys
import json
import re
import os
import datetime

LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"
STATE_DIR = r"C:\Users\Benta\.claude\hooks\.gate-state"

# audit / audits / audited / auditing  -- NOT auditor / auditory / audition
AUDIT_RE = re.compile(r"\baudit(s|ed|ing)?\b", re.IGNORECASE)

MANDATE = (
    "\u26d4 AUDIT-GATE (Cole's non-bypassable rule): you said \"audit\". This is an "
    "EXHAUSTIVE full audit - never a partial/semi-audit, never \"the main ones\", never "
    "from memory. You MUST:\n"
    "1. ENUMERATE every component FROM THE SYSTEM ITSELF (not memory): every menu / sub-menu "
    "/ option the UI actually renders (source + live), every setting / flag / config file, "
    "every picture / art / theme asset, every tool / service / script / patcher / package, "
    "every system / emulator / core.\n"
    "2. Give EVERY enumerated line a verdict: works/renders on the LIVE device / baked in "
    "source (survives a clean flash) / known issue + fix path.\n"
    "3. Verify against the LIVE system, not assumptions from source.\n"
    "4. Output ONE complete ledger. NOT done until EVERY enumerated line has a status - Cole "
    "must not be able to name a single thing that isn't on it.\n"
    "5. Completeness by construction: the list is generated from the system, so \"I forgot X\" "
    "is impossible - X is either enumerated (and checked) or the enumeration is incomplete.\n"
    "BANNED: \"audited the main ones\", auditing from memory, stopping before every line is "
    "checked, making Cole find the gaps."
)


def main():
    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except (json.JSONDecodeError, ValueError):
        data = {}

    # Prefer the explicit prompt field; fall back to the whole raw payload so a
    # renamed / missing field can NEVER cause a false-negative (fail toward firing).
    prompt = data.get("prompt") or raw
    sid = data.get("session_id", "") or "global"
    fired = bool(AUDIT_RE.search(prompt))

    try:
        with open(LOG, "a", encoding="utf-8") as lf:
            lf.write(datetime.datetime.now().isoformat() +
                     (" AUDIT-GATE FIRED" if fired else " AUDIT-GATE clear") +
                     " sid=" + sid + "\n")
    except Exception:
        pass

    # Flag this turn for the companion Stop gate (skill-stop-gate.py) so the output
    # side can verify a real audit ledger was delivered, not a blow-off.
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        flag = os.path.join(STATE_DIR, sid + ".audit")
        if fired:
            open(flag, "w").close()
        elif os.path.exists(flag):
            os.remove(flag)
    except Exception:
        pass

    if fired:
        out = {
            "systemMessage": "\U0001F50D AUDIT GATE fired -- full audit, every item, from the "
                             "live system, not memory. [audit-means-full-audit]",
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": MANDATE,
            }
        }
        sys.stdout.write(json.dumps(out))
    else:
        sys.stdout.write("{}")


if __name__ == "__main__":
    main()
