#!/usr/bin/env python3
"""RESEARCH-LOOP gate for Cole (Stop event).

research-loop-until-solved, turned into MECHANISM.

THE INSIGHT that makes this gateable:
Detecting when COLE pastes a research answer has no reliable machine signature - that
way lies the loose word-list that spammed him on 8/12. But detecting when *I* hand HIM
a research question IS exact, because he has a standing format rule:
a Pro question is ONE plain fenced block, no language tag ([[bentaco-pro-question-format]]).
So the loop is opened by MY OWN output, which is fully observable.

WHAT IT ENFORCES
1. FORMAT: if I hand him TWO OR MORE untagged question blocks in one message -> BLOCK.
   ("one fucking thing for me to copy and paste ALWAYS" - splitting makes him rage.)
2. THE LOOP: once I've asked him a research question, the loop is OPEN. I may not end a
   turn having quietly WANDERED OFF. To end a turn while it's open I must either:
     - have actually researched this turn (the research-gate flag proves a look happened), or
     - hand him the next question (a new untagged question block), or
     - declare it SOLVED/PROVEN with evidence.
   Otherwise the stop is blocked with the open question quoted back at me.

NOT BREAKING MYSELF (his explicit requirement):
- stop_hook_active guard: never blocks twice in a row. One nudge per turn, maximum.
- The flag AUTO-EXPIRES (40 turns / 24h) so a forgotten loop can never nag forever.
- A `.loop-clear` file force-clears it.
- Any error FAILS OPEN.
"""
import sys, json, re, os, datetime, time

HOOKS = r"C:\Users\Benta\.claude\hooks"
STATE = os.path.join(HOOKS, ".gate-state")
LOG = os.path.join(HOOKS, "stop-gate.log")

MAX_TURNS = 40
MAX_AGE_SEC = 24 * 3600

# An untagged fenced block: ``` immediately followed by a newline (no language tag).
UNTAGGED_BLOCK_RX = re.compile(r"```[ \t]*\r?\n(.*?)```", re.S)
# A tagged one (```bash etc) - explicitly NOT a Pro question block.
SOLVED_RX = re.compile(
    r"\bSOLVED\b|\bPROVEN\b|\bproved (?:it|out)\b|\bconfirmed solved\b"
    r"|\bthat settles it\b|\bempirical(?:ly)? (?:proof|proven)\b", re.I)
EVIDENCE_RX = re.compile(
    r"\bran it\b|\bi ran\b|\btested\b|\bPASS\b|\bverified\b|\boutput\b|\breturned\b"
    r"|\bcame back\b|\bexit code\b|\bconfirmed by\b|\bsaw it\b", re.I)


def log(m):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " RESEARCH-LOOP " + m + "\n")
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


def statefile(sid):
    return os.path.join(STATE, "loop-" + re.sub(r"[^A-Za-z0-9_-]", "", sid or "global")[:60] + ".json")


def load(sid):
    try:
        with open(statefile(sid), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def save(sid, obj):
    try:
        os.makedirs(STATE, exist_ok=True)
        tmp = statefile(sid) + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(obj, f)
        os.replace(tmp, statefile(sid))
    except Exception:
        pass


def clear(sid):
    try:
        os.remove(statefile(sid))
    except Exception:
        pass


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    try:
        # ---- loop guard: never block twice in a row ----
        if data.get("stop_hook_active"):
            log("stop_hook_active -> allow")
            print("{}")
            return

        sid = data.get("session_id", "") or "global"
        text = extract(data.get("last_assistant_message")) or ""

        # force-clear escape hatch
        if os.path.exists(os.path.join(HOOKS, ".loop-clear")):
            clear(sid)
            try:
                os.remove(os.path.join(HOOKS, ".loop-clear"))
            except Exception:
                pass
            print("{}")
            return

        # question blocks I handed him this message (untagged fence containing a '?')
        qblocks = [b for b in UNTAGGED_BLOCK_RX.findall(text) if "?" in b]

        # ---- RULE 1: never split his questions across blocks ----
        if len(qblocks) >= 2:
            log("BLOCK split-questions n=" + str(len(qblocks)))
            print(json.dumps({"decision": "block",
                  "systemMessage": "⛔ ONE-QUESTION-BLOCK GATE -- questions were split across "
                  "blocks; merging into one so you copy once. [research-loop-until-solved]",
                  "reason":
                  "FORMAT GATE: you split research questions across " + str(len(qblocks)) +
                  " separate fenced blocks. Cole's standing rule: ALL questions go in ONE "
                  "single plain fenced block, numbered inside (QUESTION 1 / QUESTION 2), so he "
                  "copies ONCE. Splitting is the exact thing that makes him rage. Merge them."}))
            return

        # ---- RULE 2: asking a question OPENS/refreshes the loop ----
        if len(qblocks) == 1:
            save(sid, {"open": True, "question": qblocks[0][:400],
                       "opened_at": time.time(), "turns": 0})
            log("loop OPENED")
            print("{}")
            return

        st = load(sid)
        if not st or not st.get("open"):
            print("{}")
            return

        # ---- auto-expire so a stale loop can never nag forever ----
        turns = int(st.get("turns", 0)) + 1
        age = time.time() - float(st.get("opened_at", time.time()))
        if turns > MAX_TURNS or age > MAX_AGE_SEC:
            clear(sid)
            log("loop auto-expired (turns=%d age=%.0fs)" % (turns, age))
            print("{}")
            return
        st["turns"] = turns
        save(sid, st)

        # ---- closing it: SOLVED with evidence ----
        if SOLVED_RX.search(text) and EVIDENCE_RX.search(text):
            clear(sid)
            log("loop CLOSED (solved+evidence)")
            print("{}")
            return

        # ---- advancing it: I actually researched this turn ----
        # research-gate.py writes <sid>.ok when a look/research tool ran this turn.
        if os.path.exists(os.path.join(STATE, sid + ".ok")):
            log("loop advancing (research happened this turn)")
            print("{}")
            return

        q = (st.get("question") or "").strip().replace("\n", " ")[:180]
        log("BLOCK wandered off, loop still open")
        print(json.dumps({"decision": "block",
              "systemMessage": "⛔ RESEARCH-LOOP GATE -- open question, no research this turn; "
              "digging the next source, not wandering off. [research-loop-until-solved]",
              "reason":
              "RESEARCH-LOOP GATE: you have an OPEN research question with Cole and you did no "
              "research this turn, asked no next question, and declared nothing solved. The open "
              "question was: \"" + q + "\". Do NOT wander off to your own thing and do NOT stop "
              "before empirical proof. Either dig the next source yourself, hand him the NEXT "
              "question in ONE fenced block, or state plainly it is SOLVED and show the proof."}))
    except Exception as e:
        log("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
