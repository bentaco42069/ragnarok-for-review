#!/usr/bin/env python3
"""Non-bypassable SAFETY gate for Cole's Claude Code (every instance).

PreToolUse hook on Bash/PowerShell. Hard-DENIES catastrophic commands:
- delete/remove/format on his GAME drives (D: 476GB GameCard, E:\\roms, F:\\roms)
- physical-disk wipes/formats (dd of=/dev, mkfs, diskpart, format X:)
Additive work (cp/xcopy/scrape deploys onto the card) is NOT blocked.

HARDENED 2026-08-09 (Cole: "make the skills actually work"):
- LOGS every dangerous-hit and every error to stop-gate.log so firing is PROVABLE.
- Dangerous patterns ALWAYS deny (fail-closed against the threat).
- On an INTERNAL error (unparseable payload / exception) it ALLOWS-with-loud-log
  rather than blocking every command -- a hook BUG must never brick Cole's terminal
  (Bash is the escape hatch). Dangerous-pattern detection still runs on all valid
  input, which is the normal case.
"""
import sys
import json
import re
import datetime

LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " SAFETY-GATE " + msg + "\n")
    except Exception:
        pass


def deny(reason):
    short = "⛔ " + reason.replace("\n", " ").split(". ")[0][:150].strip()
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        },
        "systemMessage": short,
    }))


def main():
    try:
        data = json.load(sys.stdin)
    except Exception as e:
        # Cannot parse -> allow-with-log (never brick the terminal on a hook bug).
        log("PARSE-ERR fail-open allow: " + repr(e))
        print("{}")
        return
    try:
        tool = data.get("tool_name", "")
        if tool not in ("Bash", "PowerShell"):
            print("{}")
            return
        cmd = (data.get("tool_input", {}) or {}).get("command", "")
        if not cmd:
            print("{}")
            return

        reasons = []

        # physical-disk wipe / format (never accidental, always catastrophic)
        if (re.search(r"\bdd\b[^\n]*\bof=\s*(?:/dev/|\\\\\.\\physicaldrive)", cmd, re.I)
                or re.search(r"\bmkfs\b|\bdiskpart\b", cmd, re.I)
                or re.search(r"\bformat\s+[a-z]:", cmd, re.I)):
            reasons.append("physical-disk wipe / format")

        # destructive op (rm/rmdir/erase/del/rd) targeting his GAME drives
        destruct = r"\b(?:rm|rmdir|erase|del|rd)\b"
        gamedrive = r"(?:[dD]:[\\/]|/d/|[eE]:[\\/]roms|/e/roms|[fF]:[\\/]roms|/f/roms)"
        if re.search(destruct, cmd, re.I) and re.search(gamedrive, cmd, re.I):
            reasons.append("delete/remove targeting a GAME drive (D: GameCard / E:\\roms / F:\\roms)")

        # system shutdown / reboot / power-off / fork-bomb - an instance must NEVER take
        # Cole's machine down (the "scraper shut down my system" class).
        if (re.search(r"\b(?:shutdown|reboot|halt|poweroff)\b", cmd, re.I)
                or re.search(r"\binit\s+[06]\b", cmd)
                or re.search(r"\b(?:Stop-Computer|Restart-Computer)\b", cmd, re.I)
                or re.search(r":\s*\(\s*\)\s*\{\s*:\s*\|\s*:\s*&", cmd)):
            reasons.append("system shutdown / reboot / power-off (or fork-bomb)")

        if reasons:
            reason = (
                "SAFETY-GATE (non-bypassable): BLOCKED - " + "; ".join(reasons) + ". "
                "This risks Cole's 476GB of games, a disk wipe, or taking his SYSTEM DOWN. "
                "NEVER delete/format on D:/E:\\roms/F:\\roms, wipe a disk, or shut down/reboot "
                "his machine. If he truly wants this, get his explicit exact-target confirmation "
                "in chat first."
            )
            log("DENY: " + "; ".join(reasons) + " :: " + cmd[:120])
            deny(reason)
            return
        print("{}")
    except Exception as e:
        # Internal error -> allow-with-loud-log (a hook bug must not brick the terminal).
        log("FATAL fail-open allow: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
