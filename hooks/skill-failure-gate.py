#!/usr/bin/env python3
"""SKILL-FAILURE gate for Cole. Wired to BOTH UserPromptSubmit and Stop.

Cole's rule (2026-08-17): "The moment I say that a skill has failed it needs to be
reinforced automatically. The moment I say something about a skill failing to you, that
means you go fix it. You PAUSE what you were doing and you go fix the problem I just
told you."

HOW IT WORKS
- UserPromptSubmit: if his message names one of his skills, or says a skill failed /
  broke / got ignored, we arm a flag naming it and inject a PAUSE-AND-FIX instruction.
  (Non-blocking - his prompt always goes through. A false positive costs a reminder,
  nothing more.)
- Stop: if the flag is armed and my reply shows no sign of having fixed the skill, the
  turn is BLOCKED once with the skill named.

NOT BREAKING MYSELF
- stop_hook_active guard: never blocks twice in a row.
- The flag auto-expires after 2 turns, so it can never nag forever.
- Any error FAILS OPEN.
"""
import sys, json, os, re, datetime, time

HOOKS = r"C:\Users\Benta\.claude\hooks"
STATE = os.path.join(HOOKS, ".gate-state")
SKILLS_DIR = r"C:\Users\Benta\.claude\skills"
LOG = os.path.join(HOOKS, "stop-gate.log")
MAX_TURNS = 2


def log(m):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " SKILL-FAILURE " + m + "\n")
    except Exception:
        pass


def skill_names():
    try:
        return [d for d in os.listdir(SKILLS_DIR)
                if os.path.isdir(os.path.join(SKILLS_DIR, d))]
    except Exception:
        return []


FAIL_RX = re.compile(
    r"\bskills?\b[^.?!]{0,60}\b(fail|failed|failing|broke|broken|not work|isn'?t work|"
    r"doesn'?t work|didn'?t work|stopped work|ignor|disrespect|disregard|not being follow|"
    r"reinforce|gated|suggestion)"
    r"|\b(fail|failed|broke|broken|ignor|disrespect|disregard|reinforce)[^.?!]{0,60}\bskills?\b",
    re.IGNORECASE)

FIXED_RX = re.compile(
    r"\breinforced\b|\bhardened\b|\bfixed the skill\b|\bupdated the skill\b|\bskill\.md\b"
    r"|\bgated it\b|\badded (?:a |the )?(?:gate|anchor|rule)\b|\bwired\b|\bwrote it into\b",
    re.IGNORECASE)


def flagfile(sid):
    return os.path.join(STATE, "skillfail-" + re.sub(r"[^A-Za-z0-9_-]", "", sid or "global")[:60] + ".json")


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    try:
        event = data.get("hook_event_name", "") or ""
        sid = data.get("session_id", "") or "global"
        ff = flagfile(sid)

        # ---------------- input side ----------------
        if event == "UserPromptSubmit":
            text = data.get("user_input", "") or ""
            named = [s for s in skill_names() if s.replace("-", " ").lower() in text.lower()
                     or s.lower() in text.lower()]
            if named or FAIL_RX.search(text):
                try:
                    os.makedirs(STATE, exist_ok=True)
                    with open(ff, "w", encoding="utf-8") as f:
                        json.dump({"skills": named, "at": time.time(), "turns": 0}, f)
                except Exception:
                    pass
                which = (", ".join(named) if named else "the skill he just described")
                log("ARMED :: " + which)
                print(json.dumps({
                    "systemMessage": "⚠️ SKILL-FAILURE GATE -- you flagged a skill failing; "
                    "pausing to FIX that skill first. [skills]",
                    "hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext":
                        "SKILL-FAILURE REPORTED BY COLE (" + which + "). His standing rule: "
                        "PAUSE what you were doing and FIX THAT SKILL FIRST. Do not finish the "
                        "other task first, do not just agree. Go read that SKILL.md, add the "
                        "specific failure that just happened as a dated anchor, and gate it if "
                        "it can be gated. Then say what you changed."}}))
                return
            print("{}")
            return

        # ---------------- output side ----------------
        if data.get("stop_hook_active"):
            print("{}")
            return

        if not os.path.exists(ff):
            print("{}")
            return

        try:
            st = json.load(open(ff, encoding="utf-8"))
        except Exception:
            os.remove(ff)
            print("{}")
            return

        turns = int(st.get("turns", 0)) + 1
        if turns > MAX_TURNS:
            try:
                os.remove(ff)
            except Exception:
                pass
            log("auto-expired")
            print("{}")
            return
        st["turns"] = turns
        try:
            json.dump(st, open(ff, "w", encoding="utf-8"))
        except Exception:
            pass

        text = data.get("last_assistant_message") or ""
        if isinstance(text, list):
            text = " ".join(b.get("text", "") for b in text
                            if isinstance(b, dict) and b.get("type") == "text")
        text = text or ""

        if FIXED_RX.search(text):
            try:
                os.remove(ff)
            except Exception:
                pass
            log("satisfied - skill was addressed")
            print("{}")
            return

        which = ", ".join(st.get("skills") or []) or "the skill he described"
        log("BLOCK - skill failure not addressed :: " + which)
        print(json.dumps({"decision": "block",
              "systemMessage": "⛔ SKILL-FAILURE GATE -- the skill you said failed isn't fixed "
              "yet; fixing it before moving on. [skills]",
              "reason":
              "SKILL-FAILURE GATE: Cole told you a skill failed (" + which + ") and you have "
              "not fixed it. His rule: PAUSE what you were doing and fix THAT first. Open the "
              "SKILL.md, add the exact failure that just happened as a dated anchor, gate it if "
              "it can be gated, and say plainly what you changed. Then carry on."}))
    except Exception as e:
        log("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
