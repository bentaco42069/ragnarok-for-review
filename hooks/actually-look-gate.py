#!/usr/bin/env python3
"""ACTUALLY-LOOK-AT-THE-DATA gate for Cole (Stop event).

actually-look-at-the-data rule 4 -> MECHANISM:
  "'I checked it' is banned unless you can quote the specific value you saw.
   No vague 'verified'/'confirmed' -- name the data or don't claim it."

FIRES (blocks the stop, once) if the last message makes a VERIFICATION / rubber-stamp
claim (checks out / looks good / verified / confirmed / I checked it / all OK / no issues)
but quotes NO concrete value anywhere in the message -- no number, no `backtick` value,
no PASS, no '=', no '->'. A bare "looks good" with nothing behind it is the rubber-stamp
this kills. A claim that names the real value passes.

SAFETY ([[bentaco-never-tool-blocking-hooks]]):
- stop_hook_active loop guard: NEVER blocks twice in a row -> can never brick.
- Any error FAILS OPEN.
"""
import sys, json, re, datetime

LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"

VERIFY_RX = re.compile(
    r"\b(?:checks out|looks good|looks right|looks fine|all good|all ok|all clear|good to go|"
    r"no issues|zero issues|0 issues|it'?s right|that'?s right|that'?s correct|"
    r"double[- ]?checked|triple[- ]?checked)\b"
    r"|\bi (?:checked|verified|confirmed) (?:it|that|them|these|everything|the)\b",
    re.IGNORECASE)

# A concrete value / evidence token. If ANY of these is in the message, it is not a bare
# rubber-stamp -> allow. Deliberately broad so it only catches truly evidence-free claims.
EVIDENCE_RX = re.compile(
    r"\d|`[^`]+`|\bPASS\b|=|->|\u2192|\bshows?\b|\bvalue\b|\bmatch(?:es|ed)?\b|\breturned\b"
    r"|\boutput\b|\bexit code\b|\bhash\b|\bidentical\b",
    re.IGNORECASE)


def log(m):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " ACTUALLY-LOOK " + m + "\n")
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
        if VERIFY_RX.search(text) and not EVIDENCE_RX.search(text):
            log("BLOCK bare-rubber-stamp")
            print(json.dumps({"decision": "block",
                  "systemMessage": "⛔ ACTUALLY-LOOK GATE -- 'looks good' with no value; going to "
                  "quote the real number vs expected. [actually-look-at-the-data]",
                  "reason":
                  "ACTUALLY-LOOK GATE: you said something 'checks out / looks good / verified' but "
                  "quoted NO actual value. Cole's rule 4: '\"I checked it\" is banned unless you can "
                  "quote the specific value you saw.' State the ACTUAL value next to the EXPECTED one "
                  "(e.g. 'shows 920, supposed to be 4266 -- don't match'), or don't claim it. Go read "
                  "the real number, then say it."}))
            return
        print("{}")
    except Exception as e:
        log("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
