#!/usr/bin/env python3
"""PROTECT + BUDGET gate for Cole (PreToolUse).

Two of his skills turned into MECHANISM instead of advice:

1. leave-what-works-alone / no-revert  ->  PROTECTED PATHS
   Anything he has blessed as working is listed in .protected-paths.txt.
   Writes/edits to it, and destructive shell commands aimed at it, are BLOCKED.
   ("you go into stuff that's working and rip them to shreds")

2. conserve-models  ->  BUDGET
   * Agent/Task sub-agents are BLOCKED (each one silently burns his budget, and
     he has a standing no-multi-agent/no-workflows rule).
   * A per-TURN tool-call cap. Counted by prompt_id (one uuid per user turn), so
     no reset hook is needed. At the cap the turn is stopped and he gets told
     what it was spent on, instead of me quietly burning 7% of his week.

SAFETY (8/12 self-lock lesson):
- Read/Grep/Glob/LS/Web* are NEVER blocked, at any call count. Research always works.
- Writes to memory/, hooks/, skills/, scratchpad are NEVER blocked.
- Any internal error FAILS OPEN. A bug here must never cage him out of his own tools.
- Every deny is logged to build-audit.log so he can audit it.
"""
import sys, json, os, re, datetime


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

CLAUDE = r"C:\Users\Benta\.claude"
HOOKS = os.path.join(CLAUDE, "hooks")
STATE = os.path.join(HOOKS, ".gate-state")
PROTECTED_FILE = os.path.join(HOOKS, ".protected-paths.txt")
OVERRIDE = os.path.join(HOOKS, ".budget-override")
AUDIT = os.path.join(HOOKS, "build-audit.log")

SOFT_CAP = 30      # tell him
HARD_CAP = 48      # stop and report

NEVER_BLOCK = {"Read", "Grep", "Glob", "LS", "NotebookRead",
               "WebSearch", "WebFetch", "ToolSearch"}
EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}

SAFE_PATH_RX = re.compile(
    r"\\\.claude\\(hooks|skills|memory|plans)\\|\\memory\\|daily-log\.md"
    r"|\\scratchpad\\|\\Temp\\claude\\", re.IGNORECASE)

READONLY_SHELL_RX = re.compile(
    r"^\s*(grep|rg|cat|head|tail|ls|dir|find|wc|stat|file|du|df|which|where|echo|pwd|"
    r"Get-Content|Get-ChildItem|Select-String|Test-Path|Get-Item|Resolve-Path)\b",
    re.IGNORECASE)

DESTRUCTIVE_RX = re.compile(
    r"\brm\s+-[rf]|\brm\s+-\w*[rf]|\bRemove-Item\b|\bdel\s+/|\brmdir\b|\bformat\b"
    r"|\bmv\b|\bMove-Item\b|\b>\s*\S|\btruncate\b|\bdd\s+if=", re.IGNORECASE)


def audit(m):
    try:
        with open(AUDIT, "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().isoformat() + " " + m + "\n")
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


def norm(s):
    """Lowercase and unify separators so /c/Users/... and C:\\Users\\... both match."""
    return (s or "").lower().replace("/", "\\")


def protected_list():
    out = []
    try:
        with open(PROTECTED_FILE, encoding="utf-8") as f:
            for ln in f:
                # strip INLINE comments too - a trailing "# note" used to become part of
                # the pattern, so every protected entry silently matched nothing.
                ln = ln.split("#", 1)[0].strip()
                if ln:
                    out.append(norm(ln))
    except Exception:
        pass
    return out


def main():
    raw = ""
    try:
        raw = sys.stdin.read()
        data = json.loads(raw)
    except Exception:
        print("{}")
        return

    try:
        tool = data.get("tool_name", "") or ""
        pid = data.get("prompt_id", "") or data.get("session_id", "") or "global"
        ti = data.get("tool_input", {}) or {}

        sid = data.get("session_id", "") or "global"
        skey = re.sub(r"[^A-Za-z0-9_-]", "", sid)[:60]
        seen_file = os.path.join(STATE, "seen-" + skey + ".txt")

        # ---- research is sacred: never blocked, never counted against the cap ----
        # A Read also RECORDS that this file's identity was confirmed -> feeds the
        # stop-assuming gate below.
        if tool in NEVER_BLOCK or tool.startswith("mcp__"):
            if tool in ("Read", "NotebookRead"):
                try:
                    fp = norm(ti.get("file_path") or ti.get("notebook_path") or "")
                    if fp:
                        os.makedirs(STATE, exist_ok=True)
                        with open(seen_file, "a", encoding="utf-8") as f:
                            f.write(fp + "\n")
                except Exception:
                    pass
            print("{}")
            return

        # ---- ANTI-SELF-LOCK: writes to memory/hooks/skills/scratchpad are allowed
        # BEFORE any counter or agent check. Without this, hitting the call cap would
        # also block writing the override file that clears the cap = a dead session.
        if tool in EDIT_TOOLS:
            _p = (ti.get("file_path") or ti.get("notebook_path") or "")
            if SAFE_PATH_RX.search(_p or ""):
                print("{}")
                return

        # ---- LOOKING is never capped. The cap exists to stop me GRINDING, not to
        # stop me seeing. Before this, hitting the cap blocked even `ls`. ----
        if tool in ("Bash", "PowerShell"):
            _c = ti.get("command", "") or ""
            if READONLY_SHELL_RX.match(_c.strip()):
                print("{}")
                return

        # ---- conserve-models: no sub-agents ----
        if tool in ("Agent", "Task"):
            if not os.path.exists(OVERRIDE):
                audit("DENY sub-agent (" + tool + ") - conserve-models")
                deny("BUDGET GATE: sub-agents are blocked. Cole's standing rule is no "
                     "multi-agent / no workflows, and each agent silently burns his budget. "
                     "Do the work yourself. If he explicitly asked for an agent, he can say so "
                     "and you may create .claude\\hooks\\.budget-override.")
                return

        # ---- conserve-models: per-turn call cap ----
        try:
            os.makedirs(STATE, exist_ok=True)
            cf = os.path.join(STATE, "calls-" + re.sub(r"[^A-Za-z0-9_-]", "", pid)[:60] + ".txt")
            n = 0
            if os.path.exists(cf):
                try:
                    n = int(open(cf).read().strip() or "0")
                except Exception:
                    n = 0
            n += 1
            with open(cf, "w") as f:
                f.write(str(n))
            if n > HARD_CAP and not os.path.exists(OVERRIDE):
                audit("DENY call-cap n=" + str(n) + " tool=" + tool)
                deny("BUDGET GATE: " + str(n) + " tool calls on this ONE turn. Cole's budget is "
                     "finite and he has been burned by exactly this (7% of a week in 3 hours, "
                     "nothing fixed). STOP now: tell him plainly what you spent it on, what is "
                     "actually done, and what is still open. Do not keep grinding.")
                return
        except Exception:
            pass

        # ---- leave-what-works-alone: protected paths ----
        prot = protected_list()
        if tool in EDIT_TOOLS:
            path = (ti.get("file_path") or ti.get("notebook_path") or "")
            if SAFE_PATH_RX.search(path or ""):
                print("{}")
                return
            low = norm(path)
            for p in prot:
                if p and p in low:
                    audit("DENY protected-path " + tool + " -> " + path[:120])
                    deny("PROTECTED: '" + p + "' is on Cole's do-not-touch list (he blessed it as "
                         "working, or forbade it outright). Do NOT edit it. If you believe it must "
                         "change, ask him first and show him why.")
                    return

        if tool in ("Bash", "PowerShell"):
            cmd = strip_heredocs(ti.get("command", "") or "")
            low = norm(cmd)
            mdes = DESTRUCTIVE_RX.search(cmd)
            if mdes:
                # PRECISION: the protected path must be the TARGET of the destructive
                # token (same clause / within a short window), not merely present somewhere
                # else in a long script. Without this, ANY command that happened to mention
                # a protected name got blocked - which caged legitimate work, including my
                # own test runs.
                _seg = low[mdes.start():]
                _end = re.search(r"[;&|\n]", _seg)
                window = _seg[:_end.start()] if _end else _seg[:160]
                for p in prot:
                    if p and p in window:
                        audit("DENY destructive-on-protected :: " + cmd[:140])
                        deny("PROTECTED: that command is destructive and targets '" + p +
                             "', which is on Cole's do-not-touch list. Do NOT run it. Ask him.")
                        return
        print("{}")
    except Exception as e:
        audit("FATAL fail-open: " + repr(e))
        print("{}")


if __name__ == "__main__":
    main()
