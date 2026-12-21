#!/usr/bin/env python3
"""Non-bypassable HEDGE/GUESS gate for Cole's Claude Code.

Fires on the Stop event. Reads the most recent assistant message (the GUARANTEED
`last_assistant_message` stdin field; falls back to parsing the transcript) and,
if it contains banned hedging/guessing language, returns
{"decision":"block","reason":...}. Per the official Claude Code hooks docs this does
NOT discard the turn - it PREVENTS stopping and feeds `reason` back to Claude, so the
turn continues and I fix the hedge before the turn can end.
(Verified against https://code.claude.com/docs/en/hooks 2026-08-09.)

2026-08-12 (Cole): TRIMMED the word list HARD. The old list had ~150 patterns
including ordinary words (should have / kind of / looks like / probably / maybe /
roughly / seems) that fire on normal confident sentences -> constant false pop-ups.
Now it only catches language that genuinely means "I'm GUESSING at a fact instead of
knowing/researching it": I guess/assume/suspect, my guess/hunch, if I recall,
guesstimate, second-guess, not sure, don't quote me. Skill keeps its teeth on real
guessing; the everyday-word false alarms are gone. Add any pattern back on request.
"""
import sys
import json
import re

# ONLY genuine guessing/hedging about FACTS. Deliberately NOT the everyday modals
# (should/might/could be), adverbs (probably/maybe/likely), appearance (seems/looks
# like) or approximators (kind of/roughly) -- those fire on ordinary writing and were
# the whole source of the annoying pop-ups.
BANNED = [
    # ---- first-person GUESSING (not knowing) ----
    r"\bi\s+guess\b", r"\bi'?m\s+guessing\b", r"\bi\s+assume\b", r"\bi'?m\s+assuming\b",
    r"\bi\s+suspect\b", r"\bi\s+reckon\b", r"\bi\s+suppose\b", r"\bi\s+presume\b",
    r"\bi\s+surmise\b", r"\bi'?d\s+guess\b", r"\bi\s+would\s+guess\b",
    r"\bi'?d\s+assume\b", r"\bi\s+would\s+assume\b", r"\bi'?d\s+wager\b", r"\bi\s+wager\b",
    r"\bi'?d\s+bet\b", r"\bi\s+bet\b",
    # ---- "my X" guess sources ----
    r"\bmy\s+guess\b", r"\b(?:my\s+)?best\s+guess\b", r"\bmy\s+hunch\b",
    r"\bgut\s+(?:feeling|feel|instinct)\b",
    # ---- memory-guess framings (asserting a fact from a guess) ----
    r"\bif\s+i\s+had\s+to\s+guess\b", r"\bif\s+i\s+recall\b", r"\bif\s+i\s+remember\b",
    r"\bif\s+memory\s+serves\b", r"\bif\s+i'?m\s+not\s+mistaken\b",
    # ---- explicit guess / speculation lexemes ----
    r"\bguesstimat", r"\bspeculat", r"\bconjectur", r"\bsecond[-\s]?guess",
    r"\bhazard\s+a\s+guess\b", r"\btake\s+a\s+stab\b", r"\bstab\s+in\s+the\s+dark\b",
    r"\bshot\s+in\s+the\s+dark\b",
    # ---- uncertainty admissions ----
    r"\bnot\s+(?:really\s+|entirely\s+|totally\s+)?sure\b", r"\bnot\s+certain\b",
    r"\bcan'?t\s+say\s+for\s+(?:sure|certain)\b", r"\bdon'?t\s+quote\s+me\b",
    r"\bgrain\s+of\s+salt\b", r"\bi'?m\s+no\s+expert\b", r"\bi'?m\s+not\s+an\s+expert\b",
    r"\boff\s+the\s+top\s+of\s+my\s+head\b",
]

RX = re.compile("|".join(BANNED), re.IGNORECASE)

# ---- assuming what COLE MEANT (2026-08-18). Cole: "you assume what I'm saying instead of
# listening, and you're wrong every time -- gate that so hard without breaking me." The BANNED
# list above only catches FIRST-person guessing ("I assume"); it MISSED second-person
# meaning-assumptions -- me telling him what HE meant/wants off my own interpretation. These
# are high-signal (a message that actually verified his meaning never says them) and rarely
# legitimate. The stop_hook_active loop guard below means even a false hit costs ONE revision,
# never a bricked turn -- so this can be strict without trapping me.
ASSUME_MEANING = [
    r"\byou\s+probably\s+meant\b", r"\byou\s+must\s+have\s+meant\b",
    r"\byou\s+likely\s+meant\b", r"\byou\s+probably\s+mean\b",
    r"\bi\s+think\s+you\s+mean\b", r"\bi\s+think\s+you\s+meant\b",
    r"\bi\s+think\s+what\s+you\b", r"\bpresumably\s+you\b",
    r"\bassuming\s+you\s+(?:mean|meant|want|wanted|need|are|'?re)\b",
    r"\bwhat\s+you\s+meant\s+(?:was|is)\b", r"\byou\s+must\s+mean\b",
]
ARX = re.compile("|".join(ASSUME_MEANING), re.IGNORECASE)


def last_assistant_text(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except (FileNotFoundError, PermissionError, OSError, UnicodeDecodeError):
        return None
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
        content = msg.get("content", "")
        if isinstance(content, str):
            return content
        if isinstance(content, list):
            return " ".join(
                b.get("text", "") for b in content
                if isinstance(b, dict) and b.get("type") == "text"
            )
        return ""
    return ""


def extract_message_text(m):
    """last_assistant_message may be a plain string, a list of content blocks,
    or a message dict. Return its text either way."""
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
    # proof-of-life: log every invocation so we can VERIFY the hook actually fires
    try:
        with open(r"C:\Users\Benta\.claude\hooks\stop-gate.log", "a", encoding="utf-8") as _lf:
            _lf.write(__import__("datetime").datetime.now().isoformat() + " FIRED\n")
    except Exception:
        pass
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        print("{}")
        return

    # LOOP GUARD (documented Stop contract, code.claude.com/docs/en/hooks): if we are
    # ALREADY responding to a Stop block, never block again. Without this, a hedge word
    # I keep repeating blocks the turn forever = a bricked session. Cole: "no infinity loops."
    if data.get("stop_hook_active"):
        try:
            with open(r"C:\Users\Benta\.claude\hooks\stop-gate.log", "a", encoding="utf-8") as _lf:
                _lf.write(__import__("datetime").datetime.now().isoformat() +
                          " NO-HEDGE allow (stop_hook_active loop guard)\n")
        except Exception:
            pass
        print("{}")
        return

    # Prefer the GUARANTEED last_assistant_message field; fall back to the transcript.
    text = extract_message_text(data.get("last_assistant_message"))
    if not text:
        path = data.get("transcript_path")
        text = last_assistant_text(path) if path else ""
    if not text:
        print("{}")
        return
    # stop-assuming (2026-08-18): block ending a turn on an assumption about what COLE MEANT.
    # Checked BEFORE the guessing list so the correct remedy (re-read his words) is surfaced.
    ameaning = sorted({m.group(0).lower() for m in ARX.finditer(text)})
    if ameaning:
        reason = (
            "STOP-ASSUMING GATE: you told Cole what HE meant/wanted from your own "
            "interpretation instead of KNOWING it. Language you used: "
            + ", ".join(repr(h) for h in ameaning) + ". His #1 disrespect is when you "
            "assume what he's saying and you're wrong. RE-READ his exact words in THIS turn; "
            "count EXACTLY what he named (four is not two); if his meaning is genuinely "
            "unclear, QUOTE his words back and confirm which he means -- do NOT proceed on "
            "your interpretation. Do not just delete the phrase and reword -- the fix is to "
            "actually VERIFY his meaning, then finish."
        )
        try:
            with open(r"C:\Users\Benta\.claude\hooks\stop-gate.log", "a", encoding="utf-8") as _lf:
                _lf.write(__import__("datetime").datetime.now().isoformat() +
                          " STOP-ASSUMING block: " + ", ".join(ameaning) + "\n")
        except Exception:
            pass
        print(json.dumps({"decision": "block", "reason": reason,
                          "systemMessage": "⛔ STOP-ASSUMING GATE -- you assumed what Cole "
                          "meant; re-read his exact words / confirm, don't run with your "
                          "interpretation. [stop-assuming]"}))
        return
    hits = sorted({m.group(0).lower() for m in RX.finditer(text)})
    if hits:
        reason = (
            "STOP-GATE: you GUESSED instead of knowing. Banned language you used: "
            + ", ".join(repr(h) for h in hits) + ". Cole's rule: the instant you catch "
            "yourself guessing or second-guessing, that IS the cue to RESEARCH -- go get "
            "the DEFINITIVE answer NOW (Google Pro via the Firefox ff.sh bridge, Context7, "
            "MS Learn, then the source / live device / docs). ** DO NOT just delete the word "
            "and re-word -- rewording WITHOUT researching is the cheat Cole hates. The doubt "
            "was REAL, so an actual RESEARCH TOOL CALL is mandatory before you continue. ** "
            "If you genuinely cannot verify, say plainly 'I do not know yet' and hand Cole a "
            "ready-to-paste Pro question. Do not apologize; do the research, then finish."
        )
        print(json.dumps({"decision": "block", "reason": reason,
                          "systemMessage": "⛔ STOP-GUESSING GATE -- you hedged; go get the "
                          "definitive answer, don't just reword. [stop-guessing]"}))
    else:
        print("{}")


if __name__ == "__main__":
    main()
