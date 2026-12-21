#!/usr/bin/env python3
"""HOLLOW-CLAIM gate for Cole (Stop event).

no-hollow-builds turned into MECHANISM.

Cole's history: told Thor and Odin were "built", found a command window with ONE
option and the same program wearing a new name. Told the scraper was "fixed" when
the code had never been RUN. Told a connector was "DONE - and I PROVED it" while it
was a rotating URL he'd already rejected. He ALWAYS discovers the emptiness himself.

RULE ENFORCED HERE: you may not END A TURN on a completion claim
("built / done / fixed / working / complete / ready / shipped / proved")
unless the same message ALSO carries BOTH:
  (a) EVIDENCE it was exercised - ran it, tested it, output/PASS/verified, and
  (b) an IN vs OUT accounting - what is present and what is still missing.

If either is absent the stop is BLOCKED and the claim must be corrected or backed up.

LOOP SAFETY (documented contract): if stop_hook_active is true we NEVER block again -
one correction per turn, then the conversation always continues. A Stop hook that can
block forever would brick the session; this one provably cannot.
Any error FAILS OPEN.
"""
import sys, json, re, os, datetime

LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"

# A strong claim that a DELIVERABLE is finished. Tight on purpose.
CLAIM_RX = re.compile(
    r"\bit'?s (?:built|done|fixed|working|complete|live|ready)\b"
    r"|\b(?:is|are) now (?:built|done|fixed|working|complete|live|ready)\b"
    r"|\bfully (?:built|working|done|implemented)\b"
    r"|\ball (?:set|done|working)\b"
    r"|\bbuild (?:is )?complete\b"
    r"|\bi (?:built|finished|completed) (?:it|the|your)\b"
    r"|\bthat'?s (?:it |now )?(?:built|done|fixed|working)\b"
    r"|\bproved it\b|\bproven working\b",
    re.IGNORECASE)

# Evidence that it was actually EXERCISED, not just written/deployed.
EVIDENCE_RX = re.compile(
    r"\bran it\b|\bi ran\b|\bre-?ran\b|\btested\b|\btest(?:s)? pass\b|\ball (?:phases|tests) pass\b"
    r"|\bPASS\b|\bverified\b|\bverif(?:ied|y) by\b|\bexercised\b|\bconfirmed by\b"
    r"|\boutput\b|\breturned\b|\bcame back\b|\bread back\b|\bwatched it\b|\bsaw it\b"
    r"|\bexit code\b|\bscreenshot\b",
    re.IGNORECASE)

# The IN vs OUT accounting his skill demands.
INOUT_RX = re.compile(
    r"\bwhat'?s (?:in|out)\b|\bIN vs\.? OUT\b|\bstill (?:open|out|missing|not done)\b"
    r"|\bnot done\b|\bstill OUT\b|\bwhat is not\b|\bremaining\b|\bnot yet\b"
    r"|\bdid NOT\b|\bstill needs\b|\bopen:\b|\bOUT:\b",
    re.IGNORECASE)


def log(m):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " HOLLOW-GATE " + m + "\n")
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
        # LOOP GUARD - documented contract. Never block twice in a row.
        if data.get("stop_hook_active"):
            log("stop_hook_active -> allow (loop guard)")
            print("{}")
            return

        text = extract(data.get("last_assistant_message")) or ""
        m = CLAIM_RX.search(text)
        if not m:
            print("{}")
            return

        has_ev = bool(EVIDENCE_RX.search(text))
        has_io = bool(INOUT_RX.search(text))
        if has_ev and has_io:
            log("claim ok (evidence+inout): " + m.group(0))
            print("{}")
            return

        missing = []
        if not has_ev:
            missing.append("EVIDENCE you exercised it (ran it and saw it work - not 'the code is "
                           "there', not 'it's deployed', not reading the label)")
        if not has_io:
            missing.append("an IN vs OUT accounting (every item of the agreed list: what is really "
                           "present, and what is still missing)")

        reason = ("HOLLOW-BUILD GATE: you claimed \"" + m.group(0) + "\" but the message is missing "
                  + " AND ".join(missing) + ". Cole has been handed empty Thor/Odin shells and an "
                  "unrun 'fixed' scraper - he ALWAYS finds the emptiness himself. Either back the "
                  "claim with what you ran and what is IN vs OUT, or drop the claim and say plainly "
                  "what is actually done and what is not.")
        log("BLOCK :: " + m.group(0) + " :: missing=" + str(len(missing)))
        print(json.dumps({"decision": "block", "reason": reason,
                          "systemMessage": "⛔ NO-HOLLOW-BUILD GATE -- I claimed done without "
                          "proof; backing it with IN/OUT + what I ran, or dropping it. "
                          "[no-hollow-builds]"}))
    except Exception as e:
        log("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
