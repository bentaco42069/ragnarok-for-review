#!/usr/bin/env python3
"""KNOW-MY-OS-IDENTITY gate for Cole (Stop event).

know-my-os-identity skill -> MECHANISM.

The OS identity is a set of CONSTANTS I must always know and NEVER guess/ask/suggest:
  - Bentacos Ragnarok = the handheld OS ; RETROROK = the PC build.
  - Text on his art/plaque/sign/theme is ALWAYS the OS name -- never a tagline, never
    "Bentaco the Destroyer", never invented.
  - AI image generators CANNOT spell our names/runes -- never ask one to render our text.

The 8/12 failures this catches:
  1. Asking him what the OS / art is called (floating a name instead of knowing it).
  2. Asking a generator to engrave/spell our name or runes into art (guaranteed garble).

FIRES (blocks the stop, once) if my last message ASKS what to name the OS/art, or asks a
generator to render our names/runes. Every other message -> allow.

SAFETY ([[bentaco-never-tool-blocking-hooks]]):
- stop_hook_active loop guard: NEVER blocks twice in a row -> cannot self-lock.
- Any error FAILS OPEN.
"""
import sys, json, re, datetime

LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"

# Asking what to NAME/CALL the OS or the art (the constant I must already know).
ASK_NAME_RX = re.compile(
    r"what(?:'?s| is| do you want to| should (?:we|i)| would you)?\s*(?:call|name)\b[^.?!\n]{0,32}\b(?:it|the os|this|that|the handheld|the pc build|your os|the build)\b"
    r"|what(?:'?s)?\s+(?:is |are |should )?(?:it|this|the os|the handheld|the build|the pc build|your os)\b[^.?!\n]{0,20}\bcalled\b"
    r"|what\s+(?:name|text|word|title|wording)\b[^.?!\n]{0,32}\b(?:art|plaque|sign|theme|footer|splash|banner)\b"
    r"|what (?:do you want|should (?:i|we) (?:put|write))\b[^.?!\n]{0,24}\bon (?:the |your )?(?:art|plaque|sign|theme|banner|splash)\b"
    r"|what should (?:it|this|the os) be (?:called|named)\b",
    re.IGNORECASE)

# Asking a GENERATOR to spell/engrave/render our names or runes.
GEN_SPELL_RX = re.compile(
    r"\b(?:ask|tell|have|get|use|prompt)\b[^.?!\n]{0,40}\b(?:google pro|canva|midjourney|dall[\-\s]?e|stable diffusion|image gen\w*|the generator|an? (?:ai )?(?:image )?generator)\b[^.?!\n]{0,40}\b(?:engrave|spell|write|render|generate|put|add)\b[^.?!\n]{0,24}\b(?:name|text|word|rune|elder futhark|ragnar\w*|retrorok)\b"
    r"|\b(?:engrave|spell|render|generate)\b[^.?!\n]{0,24}\b(?:ragnar\w*|retrorok|our name|the name|runes?|elder futhark)\b[^.?!\n]{0,24}\b(?:art|image|sign|plaque|splash|logo)\b",
    re.IGNORECASE)


def log(m):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " KNOW-OS " + m + "\n")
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
        hit = None
        if ASK_NAME_RX.search(text):
            hit = ("asked what to name the OS / his art",
                   "Its names are CONSTANTS you already know: Bentacos Ragnarok = the handheld OS, "
                   "RETROROK = the PC build. Text on his art is ALWAYS the OS name -- never a tagline, "
                   "never 'Bentaco the Destroyer', never invented. Use the constant; if truly unsure, "
                   "READ the record (MEMORY.md) -- never ask him 'what's it called'.")
        elif GEN_SPELL_RX.search(text):
            hit = ("asked an AI generator to spell/render our names or runes",
                   "Image generators CANNOT spell our names / language / Elder Futhark -- they garble "
                   "every time (that is why his sign rendered 'BENTACOS RIDING A R'). Add our text with "
                   "a real tool (PIL/editor) at the correct spelling+font, then SHOW him first.")
        if hit:
            log("BLOCK :: " + hit[0])
            print(json.dumps({"decision": "block",
                  "systemMessage": "⛔ KNOW-MY-OS GATE -- use the OS's real name from the record, "
                  "don't guess or ask a generator to spell it. [know-my-os-identity]",
                  "reason":
                  "KNOW-MY-OS-IDENTITY GATE: you " + hit[0] + ". " + hit[1]}))
            return
        print("{}")
    except Exception as e:
        log("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
