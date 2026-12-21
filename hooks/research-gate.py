#!/usr/bin/env python3
"""Non-bypassable RESEARCH-FIRST gate for Cole's Claude Code (every instance).

PreToolUse hook. Hard-BLOCKS file-MODIFYING tools (Edit/Write/MultiEdit/
NotebookEdit) until a LOOK/RESEARCH step happened THIS turn (Read/Grep/Glob/
WebSearch/WebFetch/Context7/MS Learn/Task/any mcp__*). Enforces research-first,
actually-look, stay-on-task, just-do-what-i-asked, no-revert.

HARDENED 2026-08-09 (Cole: "make the skills actually work"):
- FAIL-CLOSED: on an unreadable payload or any internal error, BLOCK the action
  (deny) instead of silently allowing it. A blocked edit is recoverable (Bash still
  works); a silently-allowed edit is the fail-OPEN leak Cole kept hitting.
- LOGS every decision to stop-gate.log so firing is PROVABLE.
- Atomic per-session flag (temp + os.replace) so concurrent instances never read a
  half-written flag. State keyed by session_id; cleared each user turn by
  research-gate-reset.py.
"""
import sys
import json
import os
import datetime
import re

STATE_DIR = r"C:\Users\Benta\.claude\hooks\.gate-state"
LOG = r"C:\Users\Benta\.claude\hooks\stop-gate.log"

RESEARCH_TOOLS = {
    "Read", "Grep", "Glob", "LS", "NotebookRead",
    "WebSearch", "WebFetch", "ToolSearch", "Task", "Agent",
}
RESEARCH_PREFIX = "mcp__"
GATED_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}

# System-CHANGING command classes (Bash/PowerShell) that must be research-gated -
# the "set up a scraper / install / service without researching and crash the system"
# class Cole hit. Read-only exploration commands are deliberately NOT matched.
IMPACTFUL_RX = re.compile(
    r"\b(?:apt|apt-get|dnf|yum|pacman|zypper|apk|emerge)\s+(?:install|remove|purge|upgrade|-S)\b"
    r"|\bpip3?\s+install\b|\bnpm\s+(?:install|i|ci)\b|\bnpx\s+\S|\byarn\s+(?:add|install)\b"
    r"|\bpnpm\s+(?:add|install)\b|\bgem\s+install\b|\bcargo\s+install\b|\bgo\s+install\b"
    r"|\bchoco\s+install\b|\bwinget\s+install\b|\bscoop\s+install\b|\bbrew\s+install\b"
    r"|\bsystemctl\s+(?:start|stop|restart|enable|disable|mask)\b"
    r"|\bservice\s+\S+\s+(?:start|stop|restart)\b|\bsc(?:\.exe)?\s+(?:start|stop|create|delete|config)\b"
    r"|\bnet\s+(?:start|stop)\b|\b(?:Start|Stop|Restart|Set)-Service\b"
    r"|\bschtasks\b|\bcrontab\b|\bRegister-ScheduledTask\b"
    r"|\breg(?:\.exe)?\s+(?:add|delete|import)\b|\bNew-ItemProperty\b"
    r"|\b(?:curl|wget|iwr|Invoke-WebRequest)\b[^\n|]*\|\s*(?:sh|bash|iex|Invoke-Expression)\b"
    r"|\bbcdedit\b|\bgpupdate\b",
    re.IGNORECASE)


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " RESEARCH-GATE " + msg + "\n")
    except Exception:
        pass


def flagfile(sid):
    return os.path.join(STATE_DIR, (sid or "global") + ".ok")


def catchupfile(sid):
    return os.path.join(STATE_DIR, (sid or "global") + ".needs-catchup")


def is_catchup_read(tool, ti):
    """True if this look is a genuine state catch-up: DAILY-LOG or any memory/ file."""
    try:
        p = ""
        if tool == "Read":
            p = ti.get("file_path") or ""
        elif tool in ("Grep", "Glob"):
            p = (ti.get("path") or "") + " " + (ti.get("pattern") or "")
        p = p.lower().replace("/", "\\")
        return ("daily-log" in p) or ("\\memory\\" in p) or p.endswith("\\memory")
    except Exception:
        return False


# Forced in front of Claude right before every file change -- the semantic skills
# (stop-guessing / stop-assuming / stay-in-scope / no-hollow-builds) that a hook
# cannot detect from the outside, surfaced at the exact moment of action.
UNIVERSAL_CHECK = (
    "GATE before this change -- "
    "(1) stop-guessing: do I have PROOF (a log line / repro / a thing I ran & saw), not a hunch? "
    "(2) stop-assuming: am I acting on his EXACT words + the CONFIRMED thing (he named it / I matched it) -- NOT my interpretation, the convenient/newest file, or a MISCOUNT of what he listed (he said four, not the two I noticed)? Did I read his WHOLE message? If I'm inferring what he MEANT, STOP -- verify it or quote him back; never proceed on a guess about his meaning. "
    "(3) stay-in-scope: his exact deliverable, HIS way, his place -- not my own version? "
    "(4) newest-info-wins: is this the NEWEST dated record I actually opened, not a fuzzy memory? "
    "(5) actually-look: what is the ACTUAL value, and does it match what it should be? "
    "(6) no-hollow-builds: the WHOLE agreed list, real, and it RUNS? "
    "(7) know-the-system: if I'm CREATING something NEW, did I FIRST search his files "
    "(grep E:/Files, the install dirs, the memories) for an existing version -- and if he "
    "said 'it exists / we already built it / just add to the one there', go FIND and EXTEND "
    "that, never rebuild it? Building new is the LAST resort. "
    "If any is 'no', STOP."
)

# Skills that only matter for CERTAIN targets. Surfacing all of them every time is noise
# that gets tuned out; surfacing the RIGHT one at the moment of action is enforcement.
# (Cole 8/17: "I should not ever have to bring those up for you to start using them.")
CONTEXT_CHECKS = [
    (re.compile(r"\.dts|\.dtsi|\.dtb|kernel|u-?boot|idbloader|emmc|\bddr\b|armclk", re.I),
     "kernel-dtb-ddr-boot: am I about to write eMMC (BRICK ZONE) or SD (re-flashable)? "
     "Do I have a golden backup, and am I verifying the LIVE clock/behaviour -- not just my edit?"),
    (re.compile(r"package\.mk|patcher|distributions|image[\\/]system|\.patch\b", re.I),
     "master-the-build: is this a PATCHER (survives a clean flash), is it actually copied in "
     "package.mk BY NAME, and did I verify it in image/system -- not the build tree?"),
    (re.compile(r"\.png|\.jpg|\.svg|\bart\b|splash|theme|logo|plaque|wallpaper|icon|font|rune", re.I),
     "know-my-os-identity: is this the OS's REAL name/constant from the record (Bentacos Ragnarok "
     "= handheld, RETROROK = PC) -- not a guess, a tagline, or something I'm about to ask him? "
     "Text on his art is ALWAYS the OS name, and the ART SCENE spec is SACRED -- read it first."),
    (re.compile(r"roms|gamecard|192\.168|\bssh\b|handheld|rg43v|rk356|rocknix", re.I),
     "diagnose-his-system: do I have a fact from THIS card / THIS device that proves it -- "
     "or am I guessing from the symptom? If no fact, go get one."),
    (re.compile(r"\blog\b|crash|error|traceback|\bfail|debug", re.I),
     "master-debugger: what is the ONE thing common to everything that's broken, and have I "
     "looked at its ACTUAL value? Change one thing at a time."),
]


def skill_check(ti):
    """Universal checks + ONLY the context-relevant skill tests for THIS target."""
    try:
        blob = " ".join(str(v) for v in (ti or {}).values())[:4000]
    except Exception:
        blob = ""
    parts = [UNIVERSAL_CHECK]
    for rx, msg in CONTEXT_CHECKS:
        if rx.search(blob):
            parts.append("ALSO -- " + msg)
    return "\n".join(parts)


# kept so anything referencing the old constant still works
SKILL_CHECK = UNIVERSAL_CHECK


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
    raw = ""
    try:
        raw = sys.stdin.read()
        data = json.loads(raw)
    except Exception as e:
        # Cannot read the payload. FAIL-CLOSED only for file-MODIFYING tools (a silently
        # allowed edit is the real risk). FAIL-OPEN for everything else - Bash is the
        # escape hatch and caging it is the one unrecoverable failure.
        m = re.search(r'"tool_name"\s*:\s*"(\w+)"', raw or "")
        t = m.group(1) if m else ""
        log("PARSE-ERR (" + (t or "unknown") + ") : " + repr(e))
        if t in GATED_TOOLS:
            deny("RESEARCH-GATE: could not read hook input for " + t +
                 "; blocking this edit to be safe. Retry.")
        else:
            print("{}")
        return
    try:
        tool = data.get("tool_name", "")
        sid = data.get("session_id", "") or "global"
        try:
            os.makedirs(STATE_DIR, exist_ok=True)
        except Exception:
            pass
        ff = flagfile(sid)

        # A genuine look/research tool arms the gate for the rest of this turn.
        if tool in RESEARCH_TOOLS or tool.startswith(RESEARCH_PREFIX):
            try:
                tmp = ff + ".tmp"
                with open(tmp, "w") as f:
                    f.write("1")
                os.replace(tmp, ff)
            except Exception:
                try:
                    open(ff, "w").close()
                except Exception:
                    pass
            ti = data.get("tool_input", {}) or {}
            if is_catchup_read(tool, ti):
                try:
                    cf = catchupfile(sid)
                    if os.path.exists(cf):
                        os.remove(cf)
                    log("catchup satisfied by " + tool + " sid=" + sid)
                except Exception:
                    pass
            log("armed by " + tool + " sid=" + sid)
            print("{}")
            return

        # Gated modifying tool: require CATCH-UP (fresh session) + a look this turn.
        if tool in GATED_TOOLS:
            if os.path.exists(catchupfile(sid)):
                reason = ("CATCH-UP GATE: new session -- before changing anything, Read "
                          "DAILY-LOG.md and the relevant current-state memories so you know "
                          "what we are mid-way through. Then retry " + tool + ".")
                log("DENY " + tool + " (needs catchup) sid=" + sid)
                deny(reason)
                return
            if not os.path.exists(ff):
                reason = "RESEARCH-GATE: look first (Read/Grep/Glob), then retry " + tool + "."
                log("DENY " + tool + " (no research this turn) sid=" + sid)
                deny(reason)
                return
            log("allow " + tool + " (research done) sid=" + sid)
            # Force the semantic-skill checks in front of Claude at the moment of the edit --
            # universal ones every time, plus the ones relevant to THIS target.
            chk = skill_check(data.get("tool_input", {}) or {})
            print(json.dumps({
                "systemMessage": chk,
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "additionalContext": chk,
                },
            }))
            return

        # Bash/PowerShell: require research FIRST before a SYSTEM-CHANGING command
        # (install / service / scheduled-task / registry / download-and-run / boot config).
        # Read-only/exploration commands are never gated. FAIL-OPEN on any error here:
        # a hook bug must NEVER block the terminal (Bash is the escape hatch).
        if tool in ("Bash", "PowerShell"):
            try:
                cmd = (data.get("tool_input", {}) or {}).get("command", "") or ""
                if IMPACTFUL_RX.search(cmd) and os.path.exists(catchupfile(sid)):
                    reason = ("CATCH-UP GATE: new session -- catch up on the current state "
                              "(Read DAILY-LOG.md + memories) before running system-changing "
                              "commands. Then retry.")
                    log("DENY impactful cmd (needs catchup) sid=" + sid + " :: " + cmd[:100])
                    deny(reason)
                    return
                if IMPACTFUL_RX.search(cmd) and not os.path.exists(ff):
                    reason = "RESEARCH-GATE: research this system-changing command first, then retry."
                    log("DENY impactful cmd (no research) sid=" + sid + " :: " + cmd[:100])
                    deny(reason)
                    return
            except Exception as e:
                log("cmd-check fail-open allow: " + repr(e))
            print("{}")
            return

        # Non-gated, non-research: allow.
        print("{}")
    except Exception as e:
        # FAIL-CLOSED on any unexpected error.
        log("FATAL fail-closed deny: " + repr(e))
        deny("RESEARCH-GATE: internal error evaluating this action; blocking to be safe. Retry.")


if __name__ == "__main__":
    main()
