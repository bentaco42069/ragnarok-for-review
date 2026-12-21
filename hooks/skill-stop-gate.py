#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Companion output-side Stop gate for Cole's skills.

Runs on the Stop event (alongside no-hedge-stop.py, which handles hedging).
Reads the last assistant message and BLOCKS the turn from ending on an
output-detectable skill violation - the "teeth" that make the skills enforced
on the OUTPUT side, not just injected on the input side.

Checks (each maps to a skill; kept low-false-positive on purpose):
  - DEFERRAL  -> stay-on-task / never-stop-mid-task / bake-and-save-NOW:
      block "next session / later / circle back" punts.
  - AUDIT false-completion -> audit-means-full-audit:
      if this turn was an audit request (flag from audit-gate) AND the response
      CLAIMS the audit is done but is thin (not an enumerated ledger), block.

Non-bypassable: the harness runs it; a {"decision":"block","reason":...} keeps
the turn from ending until the violation is fixed. Loaded live (file-watcher).
"""
import sys
import json
import re
import os
import datetime

STATE_DIR = r"C:\Users\Benta\.claude\hooks\.gate-state"
LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"

# Deferral / punting work to "later" - tight idioms only (NOT bare "later").
DEFER_RX = re.compile(
    r"\bnext session\b|\bfuture session\b|\bin a (?:later|future) session\b|"
    r"\bwhen (?:we|you) (?:resume|get back|return|come back|are back)\b|"
    r"\bcircle back\b|\bpick (?:this|it|that) up later\b|"
    r"\b(?:get|come|circle) (?:to|back to) (?:that|it|this) later\b|"
    r"\bdo (?:that|it|this) next time\b|\bhandle (?:that|it|this) later\b|"
    r"\bleave (?:that|it|this) (?:for|till|until) later\b|"
    r"\bwe'?ll (?:do|tackle|handle|revisit|get to) (?:that|it|this) later\b|"
    r"\brevisit (?:this|it|that) later\b",
    re.IGNORECASE)

# CHECKPOINT / WAIT PUNT - ending the turn to ANNOUNCE waiting or "I'll do X when Y"
# instead of continuing. Cole's #1 fury: "you stopped to bother me." Tight idioms only.
WAIT_PUNT_RX = re.compile(
    r"\bi'?ll (?:confirm|report|update|verify|check|circle back|follow up|come back|"
    r"let you know|ping you|report back)\b[^.?!]{0,70}\b(?:when|once|as soon as|after|"
    r"the second|the moment|comes back|finishes|returns|lands)\b|"
    r"\bstanding by\b|\bi'?ll keep you posted\b|"
    r"\bthe (?:second|moment|instant)\b[^.?!]{0,45}\b(?:comes? back|finish(?:es)?|returns?|"
    r"lands?|is done|completes?|coughs? it up|spits? it out)\b",
    re.IGNORECASE)

# I CLAIM an audit is complete.
AUDIT_DONE_RX = re.compile(
    r"\baudit(?:ed|ing)?\b.{0,40}\b(?:complete|done|finished|everything|all of it)\b|"
    r"\bfull(?:y)? audit(?:ed)?\b|\bhere'?s (?:the|your) (?:full |complete )?audit\b|"
    r"\bcompleted the audit\b|\baudit is (?:complete|done)\b",
    re.IGNORECASE)

# Ledger markers - a real audit has many (a verdict per line).
MARKER_RX = re.compile(
    r"\u2705|\u274c|\u26a0|\bbaked\b|\blive\b|\bverdict\b|\bissue\b|"
    r"\bworks\b|\bnot done\b|\bpass\b|\bfail\b|\bsurvives\b",
    re.IGNORECASE)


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


def from_transcript(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except Exception:
        return ""
    for line in reversed(lines):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        msg = obj.get("message")
        if not isinstance(msg, dict) or msg.get("role") != "assistant":
            continue
        c = msg.get("content", "")
        if isinstance(c, str):
            return c
        if isinstance(c, list):
            return " ".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
        return ""
    return ""


def main():
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        print("{}")
        return

    # LOOP GUARD (documented Stop contract): if we are already responding to a Stop
    # block, never block again - otherwise a phrase I keep repeating loops forever.
    if data.get("stop_hook_active"):
        try:
            with open(LOG, "a", encoding="utf-8") as lf:
                lf.write(datetime.datetime.now().isoformat() +
                         " SKILL-STOP allow (stop_hook_active loop guard)\n")
        except Exception:
            pass
        print("{}")
        return

    sid = data.get("session_id", "") or "global"
    text = extract(data.get("last_assistant_message"))
    if not text:
        p = data.get("transcript_path")
        text = from_transcript(p) if p else ""
    text = text or ""

    reasons = []

    d = DEFER_RX.search(text)
    if d:
        reasons.append(
            "You DEFERRED work (\"" + d.group(0) + "\"). Cole's rule: never punt to "
            "'next session' / 'later' / 'circle back'. Do it NOW, or state plainly what "
            "is not done and why - with no deferral language."
        )

    w = WAIT_PUNT_RX.search(text)
    if w:
        reasons.append(
            "You ended the turn to ANNOUNCE waiting / \"I'll do X when Y\" (\"" + w.group(0) +
            "\") instead of continuing. Cole's #1 fury - do NOT stop to checkpoint or narrate "
            "waiting. Keep doing real work NOW; if blocked on a running background task, do the "
            "NEXT queued item; only end with a COMPLETED result or a direct question he must answer."
        )

    audit_flag = os.path.join(STATE_DIR, sid + ".audit")
    if os.path.exists(audit_flag):
        try:
            os.remove(audit_flag)
        except Exception:
            pass
        markers = len(MARKER_RX.findall(text))
        if AUDIT_DONE_RX.search(text) and (len(text.strip()) < 800 or markers < 5):
            reasons.append(
                "You claimed the audit is DONE but this is not a complete enumerated "
                "ledger (a verdict on every item enumerated FROM THE SYSTEM). Deliver the "
                "full ledger - every line with works-live / baked-in-source / known-issue - "
                "or do not claim it's done."
            )

    try:
        with open(LOG, "a", encoding="utf-8") as lf:
            lf.write(datetime.datetime.now().isoformat() +
                     (" SKILL-STOP BLOCK: " + " || ".join(r[:40] for r in reasons)
                      if reasons else " SKILL-STOP clear") +
                     " sid=" + sid + "\n")
    except Exception:
        pass

    if reasons:
        print(json.dumps({"decision": "block", "reason": " | ".join(reasons),
                          "systemMessage": "⛔ SKILL-STOP GATE -- a skill you owe Cole isn't "
                          "satisfied yet; finishing it before I stop. [skills]"}))
    else:
        print("{}")


if __name__ == "__main__":
    main()
