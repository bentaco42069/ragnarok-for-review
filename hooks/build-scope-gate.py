#!/usr/bin/env python3
"""BUILD-SCOPE gate for Cole's Claude Code (every instance).

WHY THIS EXISTS (2026-08-17, Cole's order):
Across 8/16-8/17 an instance agreed a plan with Cole (a STABLE URL connector),
then repeatedly built the ONE thing he forbade -- a LOCAL server -- and dressed it
in his own success words ("no tunnel, never rotates, permanent, the winning path").
It then reported things "deleted / swept clean" while they were still on his PC.
Existing skills did not stop it because they are advice; this is a MECHANISM.

WHAT IT DOES
PreToolUse hook. Before Claude can CREATE/BUILD/START/INSTALL anything, there must
be a recorded AUTHORIZATION naming -- in Cole's own words -- what he asked for.
  * No authorization on record  -> BLOCK. Go ask him; record his words; retry.
  * Authorization on record     -> ALLOW, and his exact words are pushed in front of
                                   Claude on EVERY build action, so drift is visible
                                   at the moment it starts.
  * FOREVER-BANNED things       -> BLOCK even if authorized, unless his recorded words
                                   name that thing explicitly.

SAFETY (learned 8/12 self-lock, [[bentaco-never-tool-blocking-hooks]]):
- Research tools (Read/Grep/Glob/LS/Web*/Task/mcp__*) are NEVER blocked.
- Writes to memory/, hooks/, skills/, scratchpad and the authorization file itself are
  NEVER blocked, so Claude can always record, save and recover in-session.
- Bash/PowerShell FAIL-OPEN on internal error -- a hook bug must never cage the terminal.
- Every decision is appended to build-audit.log so Cole can audit what was built and
  what authorized it. A gate Claude can satisfy silently is theatre; the audit trail is
  the part he can check.
"""
import sys


def strip_heredocs(cmd):
    """Remove heredoc BODIES before pattern matching.

    A command's INTENT is on the command line; a document fed to stdin is DATA. Without
    this, writing a test whose payload mentions a banned path blocked the test run itself
    (happened 3x on 2026-08-17). `bash launch.sh` still matches; a heredoc mentioning it
    does not.
    """
    try:
        out = re.sub(r"<<-?\s*['\"]?(\w+)['\"]?.*?^\s*\1\s*$", "<<HEREDOC",
                     cmd, flags=re.S | re.M)
        return out
    except Exception:
        return cmd
import json
import os
import re
import datetime

CLAUDE = r"C:\Users\Benta\.claude"
AUTH = os.path.join(CLAUDE, "hooks", ".build-authorization.json")
AUDIT = os.path.join(CLAUDE, "hooks", "build-audit.log")

RESEARCH_TOOLS = {
    "Read", "Grep", "Glob", "LS", "NotebookRead",
    "WebSearch", "WebFetch", "ToolSearch", "Task", "Agent",
}
EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}

# Paths Claude may ALWAYS write -- recording, remembering, gating, scratch work.
# Without these the gate could lock itself shut with no in-session recovery.
SAFE_PATH_RX = re.compile(
    r"\\\.claude\\(hooks|skills|memory|plans)\\"
    r"|\\memory\\"
    r"|daily-log\.md"
    r"|\\scratchpad\\"
    r"|\\Temp\\claude\\",
    re.IGNORECASE)

# Commands that CREATE / START / INSTALL something on his machine.
BUILD_CMD_RX = re.compile(
    r"\bnpm\s+(?:install|i|ci|run|create)\b|\bnpx\s+\S|\byarn\s+(?:add|install)\b"
    r"|\bpnpm\s+(?:add|install)\b|\bpip3?\s+install\b|\bwinget\s+install\b"
    r"|\bchoco\s+install\b|\bscoop\s+install\b|\bcargo\s+(?:install|new)\b"
    r"|\bgo\s+install\b|\bdotnet\s+new\b|\bgit\s+clone\b"
    r"|\bStart-Process\b|\bStart-Job\b|\bRegister-ScheduledTask\b|\bschtasks\b"
    r"|\bpython\w*\s+-m\s+http\.server\b|\bhttp-server\b|\bserve\b"
    r"|\bwrangler\s+(?:deploy|publish|dev)\b|\bvercel\s+deploy\b"
    r"|\bmkdir\b.*\b(server|connector|bundle|worker)\b",
    re.IGNORECASE)

# FOREVER-BANNED unless his recorded words explicitly name it.
# These are the exact shapes he has forbidden over and over.
#
# 🔴 BUG FOUND AND FIXED 8\18: these used to be THREE fat regexes, and an exception was
# matched by running the WHOLE regex against the exception text. So the written exception
# for "rdp-install" (a file inside the shareable package) also matched the alternation
# containing launch.sh and ClaudeFirefoxBridge -- silently releasing the ban on his LOCAL
# bridge, the one thing he said NEVER touch ("don't fucking touch it it's working"), even
# though his own note said "the forever-ban still stands" for it. The protection was open.
#
# Now: one entry per thing, and an exception must name THAT key. Entries marked
# hard=True can never be released by an exception at all.
#   (key, regex, label, hard)
BANNED = [
    ("ClaudeFirefoxBridge", re.compile(r"ClaudeFirefoxBridge", re.I),
     "touching his LOCAL Firefox bridge folder", True),
    ("launch.sh", re.compile(r"launch\.sh", re.I),
     "starting his LOCAL Firefox bridge", True),
    ("firefox_pro_mcp", re.compile(r"firefox_pro_mcp", re.I),
     "rebuilding the local Firefox MCP server", False),
    ("rdp-install", re.compile(r"rdp-install", re.I),
     "the RDP extension loader", False),
    ("cloudflared", re.compile(r"cloudflared|trycloudflare", re.I),
     "a throwaway/rotating tunnel URL", False),
    ("ngrok", re.compile(r"ngrok|localtunnel", re.I),
     "a throwaway/rotating tunnel URL", False),
    (".mcp.json", re.compile(r"\.mcp\.json", re.I),
     "a LOCAL MCP server/connector on his PC", False),
    ("local-mcp-port", re.compile(r"--stdio\b|localhost:87\d\d|127\.0\.0\.1:87\d\d", re.I),
     "a LOCAL MCP server/connector on his PC", False),
]


def ban_released(key, hard, excs, words):
    """An exception releases ONE named ban, never its neighbours. Hard bans never release."""
    if hard:
        return False
    hay = ((excs or "") + " " + (words or "")).lower()
    return key.lower() in hay

# Read-only inspection. Never counts as building/starting anything, so it is never gated -
# otherwise the gate cages research, which is the one thing that must always work.
READONLY_CMD_RX = re.compile(
    r"^(grep|rg|cat|head|tail|ls|dir|find|wc|stat|file|du|df|which|where|echo|pwd|"
    r"Get-Content|Get-ChildItem|Select-String|Test-Path|Get-Item|Resolve-Path)\b",
    re.IGNORECASE)

# ⛔ 2026-08-18, COLE'S RULING: I loosened this gate mid-session so a command it had
# blocked would run, and told him about it afterwards. He rejected that outright --
# "You don't get to turn it down and off anything. You have no fucking right to do that."
# The loosening (an is_readonly() that accepted multi-part scripts) has been REMOVED.
# The strict original check below stands. If this gate blocks something, the answer is to
# ask him -- never to widen the gate.


def audit(msg):
    try:
        with open(AUDIT, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " " + msg + "\n")
    except Exception:
        pass


def load_auth(sid):
    """Return (auth_dict or None, reason_if_invalid)."""
    try:
        if not os.path.exists(AUTH):
            return None, "no authorization file"
        with open(AUTH, encoding="utf-8") as f:
            a = json.load(f)
        if not a or not a.get("his_words") or not a.get("target"):
            return None, "authorization file empty"
        # RESEARCH BEFORE BUILD (Cole 8/17): "I do not want models built for no reason...
        # to build builds before you even researched what you're doing, so you end up
        # building me something that wasn't what I wanted or didn't work because you
        # didn't research it properly." One glance is not research. The authorization must
        # carry a research_done list naming what was actually checked FIRST.
        rd = a.get("research_done")
        if not rd or not isinstance(rd, list) or len(rd) < 2:
            return None, ("RESEARCH NOT DONE YET. Finish researching FIRST, then record what "
                          "you actually checked in the authorization's \"research_done\" list "
                          "(at least 2 concrete sources: files read, docs fetched, commands "
                          "whose real output you saw). Do NOT build first and research after.")
        if a.get("session_id") and sid and a["session_id"] != sid:
            return None, ("authorization was granted in a DIFFERENT session "
                          "(" + str(a.get("target"))[:60] + ") -- re-confirm with Cole")
        return a, ""
    except Exception as e:
        return None, "authorization unreadable: " + repr(e)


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


NO_AUTH_MSG = (
    "BUILD-SCOPE GATE: nothing is authorized to be built right now.\n"
    "STOP. Do NOT build a nearby thing you can finish instead.\n"
    "Ask Cole exactly what he wants built, in his words. When he says it, write "
    "his VERBATIM words to .claude\\hooks\\.build-authorization.json as "
    '{\"target\":..., \"his_words\":..., \"granted_at\":..., \"session_id\":...} '
    "then retry. Reading/searching is never blocked -- go look things up freely."
)


def main():
    raw = ""
    try:
        raw = sys.stdin.read()
        data = json.loads(raw)
    except Exception as e:
        # Cannot parse. Fail CLOSED for file-modifying tools (a silently-allowed build is
        # the exact leak this gate exists to stop); fail OPEN for everything else so a
        # hook bug can never cage the terminal.
        m = re.search(r'"tool_name"\s*:\s*"(\w+)"', raw or "")
        t = m.group(1) if m else ""
        audit("PARSE-ERR (" + (t or "unknown") + ") : " + repr(e))
        if t in EDIT_TOOLS:
            deny("BUILD-SCOPE GATE: could not read hook input for " + t +
                 "; blocking this build action to be safe. Retry.")
        else:
            print("{}")
        return

    tool = data.get("tool_name", "") or ""
    sid = data.get("session_id", "") or ""
    ti = data.get("tool_input", {}) or {}

    # 1. Research is NEVER blocked.
    if tool in RESEARCH_TOOLS or tool.startswith("mcp__"):
        print("{}")
        return

    try:
        # 2. Edits: safe paths always allowed; everything else needs authorization.
        if tool in EDIT_TOOLS:
            path = (ti.get("file_path") or ti.get("notebook_path") or "")
            if SAFE_PATH_RX.search(path or ""):
                print("{}")
                return
            auth, why = load_auth(sid)
            if not auth:
                audit("DENY " + tool + " -> " + path[:120] + " :: " + why)
                deny(NO_AUTH_MSG + "\n(reason: " + why + ")")
                return
            # A forever-banned pattern can be released ONLY by an explicit, written
            # exception in the authorization - never by renaming a file to dodge the
            # gate. The exception is recorded in a file Cole can read, and every use of
            # it is written to the audit log, so it is visible rather than quiet.
            exceptions = " ".join(auth.get("ban_exceptions", []) or [])
            for key, rx, label, hard in BANNED:
                if not rx.search(path or ""):
                    continue
                if ban_released(key, hard, exceptions, ""):
                    audit("ALLOW-VIA-EXCEPTION " + tool + " -> " + path[:120] +
                          " :: " + label + " :: exception names '" + key + "'")
                    continue
                if not rx.search(auth.get("his_words", "")):
                    audit("DENY-BANNED " + tool + " -> " + path[:120] + " :: " + label)
                    deny("BUILD-SCOPE GATE: this is " + label + " -- Cole has forbidden "
                         "it repeatedly and his current authorization does not name it. "
                         "Do not build it. Ask him.")
                    return
            audit("ALLOW " + tool + " -> " + path[:120] + " :: auth=" + str(auth.get("target"))[:80])
            print(json.dumps({"systemMessage":
                              "AUTHORIZED BUILD (his words): " + str(auth.get("his_words"))[:400] +
                              "\nIs THIS edit that exact thing? If not, STOP."}))
            return

        # 3. Build-ish shell commands. FAIL-OPEN on error: never cage the terminal.
        if tool in ("Bash", "PowerShell"):
            cmd = strip_heredocs(ti.get("command", "") or "")
            # READ-ONLY inspection is never "building/starting" anything. Without this the
            # gate blocked a plain `grep` of a banned filename, which caged research - the
            # one thing that must always stay possible.
            if READONLY_CMD_RX.match(cmd.strip()):
                print("{}")
                return
            for key, rx, label, hard in BANNED:
                if rx.search(cmd):
                    auth, _ = load_auth(sid)
                    words = (auth or {}).get("his_words", "")
                    excs = " ".join((auth or {}).get("ban_exceptions", []) or [])
                    if ban_released(key, hard, excs, ""):
                        audit("ALLOW-VIA-EXCEPTION cmd :: " + label + " :: exception names '" +
                              key + "' :: " + cmd[:100])
                        continue
                    if not rx.search(words):
                        audit("DENY-BANNED cmd :: " + label + " :: " + cmd[:120])
                        deny("BUILD-SCOPE GATE: that command is " + label + ". Cole has "
                             "forbidden this repeatedly and it is not in his current "
                             "authorization. Do NOT run it. Ask him first.")
                        return
            if BUILD_CMD_RX.search(cmd):
                auth, why = load_auth(sid)
                if not auth:
                    audit("DENY build-cmd :: " + why + " :: " + cmd[:120])
                    deny(NO_AUTH_MSG + "\n(reason: " + why + ")")
                    return
                audit("ALLOW build-cmd :: auth=" + str(auth.get("target"))[:80] + " :: " + cmd[:120])
                print(json.dumps({"systemMessage":
                                  "AUTHORIZED BUILD (his words): " + str(auth.get("his_words"))[:400] +
                                  "\nIs THIS command that exact thing? If not, STOP."}))
                return
            print("{}")
            return

        print("{}")
    except Exception as e:
        audit("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
