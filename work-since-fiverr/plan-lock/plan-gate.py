#!/usr/bin/env python3
"""PLAN GATE. Adds to the existing gates, removes none.
Wire to: SessionStart, PreCompact, UserPromptSubmit, PreToolUse, PostToolUse(Read).
- No change until CURRENT-PLAN.md was read in full this session, and again after compaction
  or after the plan changes.
- File edits: only paths under ALLOWED, never under OFF-LIMITS.
- Terminal: look-only commands are free; anything else must start with a COMMANDS line.
- Claude drafts the plan. It goes live only when the whole message is: PLAN GO
  PLAN OFF switches the plan off. Claude cannot edit the live plan, this gate or its state."""
import sys, json, os, re, hashlib, shutil

CLAUDE = r"C:\Users\Benta\.claude"
PLAN   = os.path.join(CLAUDE, "ragnarok-bible", "CURRENT-PLAN.md")
DRAFT  = os.path.join(CLAUDE, "ragnarok-bible", "CURRENT-PLAN-DRAFT.md")
STATE  = os.path.join(CLAUDE, "hooks", ".plan-state")
LOCKED = [PLAN, STATE + os.sep, os.path.join(CLAUDE, "hooks", "plan-gate.py")]
ALWAYS = [DRAFT, os.path.join(CLAUDE, "ragnarok-bible", "DAILY-LOG.md"),
          os.path.join(CLAUDE, "ragnarok-bible", "CURRENT-STATE.md"),
          os.path.join(CLAUDE, "hooks", ".build-authorization.json")]
EDIT  = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SHELL = {"Bash", "PowerShell"}
LOOK = {"ls","dir","cat","type","head","tail","wc","grep","rg","findstr","stat","which","where",
  "pwd","cd","set-location","echo","write-output","write-host","sha256sum","cut","uniq","tr",
  "test-path","resolve-path","measure-object","select-object","select-string","sort-object",
  "where-object","foreach-object","group-object","format-table","format-list","out-string",
  "out-null","convertfrom-json","convertto-json","compare-object","join-path","split-path"}
GIT_LOOK = {"status","log","diff","show","rev-parse","rev-list","ls-files","ls-tree"}

def norm(p): return os.path.normcase(os.path.realpath(os.path.abspath(p)))
def under(path, entries):
    p = norm(path)
    for e in entries:
        n = norm(e)
        if p == n or (e.endswith(("\\", "/")) and p.startswith(n.rstrip("\\/") + os.sep)): return True
    return False

def load():
    """None = no plan file. Otherwise dict with active/allowed/off/commands/hash."""
    if not os.path.isfile(PLAN): return None
    raw = open(PLAN, "rb").read(); out = {"active": False, "ALLOWED": [], "OFF-LIMITS": [], "COMMANDS": []}
    out["hash"] = hashlib.sha256(raw).hexdigest(); sec = None
    for line in raw.decode("utf-8-sig", "replace").splitlines():
        s = line.strip()
        if re.match(r"(?i)^STATUS:\s*ACTIVE\s*$", s): out["active"] = True; continue
        m = re.match(r"^(ALLOWED|OFF-LIMITS|COMMANDS):\s*$", s)
        if m: sec = m.group(1); continue
        if sec and s.startswith("- "): out[sec].append(s[2:].strip().strip("`"))
        elif s: sec = None
    return out

def marker(sid): return os.path.join(STATE, re.sub(r"[^\w-]", "_", sid or "global") + ".read")
def clear(sid):
    if os.path.exists(marker(sid)): os.remove(marker(sid))
def was_read(sid, h):
    try: return open(marker(sid), encoding="utf-8").read() == h
    except OSError: return False

def off_plan_segment(cmd, allowed, bash=False):
    """First part of a command that is neither look-only nor listed in COMMANDS, else None."""
    c = re.sub(r"(?i)\d?>\s*(?:\$null|/dev/null)|\d>&\d", " ", cmd)
    if c.strip() and any(c.strip() == a for a in allowed): return None
    if re.search(r">|`|<<|\]::|\.\w+\s*\(", c): return cmd.strip()[:120]
    if re.search(r"(?:^|[;|\n({=])\s*[&.]\s*[\"'$({]", c): return cmd.strip()[:120]   # & "x.exe"  /  . $script
    for seg in re.split(r"[;|&\n{}()]+", c):
        s = seg.strip()
        if not s or any(s == a or s.startswith(a + " ") for a in allowed): continue
        s2 = re.sub(r"^\$\w+\s*=\s*", "", s)
        if not bash and re.match(r"(?i)^(\$[\w:.]*|[\"'][^\"']*[\"']|\d+)(\s+-(not)?(match|like|eq|ne|gt|lt|ge|le|and|or|contains|in|replace|split|join|f)\b.*)?$", s2): continue
        w = s2.split(); first = w[0].lower()
        if first == "foreach-object" and len(w) > 1: return s[:120]
        if first in LOOK or re.match(r"^get-[a-z]+$", first): continue
        if first == "git" and len(w) > 1 and w[1].lower() in GIT_LOOK and "--output" not in s2: continue
        return s[:120]
    return None

def deny(why):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
        "permissionDecision": "deny", "permissionDecisionReason": "PLAN GATE: " + why}}))
def context(ev, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": ev, "additionalContext": text}}))

def pre(d, sid):
    tool, ti = d.get("tool_name", ""), d.get("tool_input") or {}
    if tool not in EDIT and tool not in SHELL: return
    path = ti.get("file_path") or ti.get("notebook_path") or ""
    if tool in EDIT:
        if path and not os.path.isabs(path): path = os.path.join(d.get("cwd") or os.getcwd(), path)
        if under(path, LOCKED): return deny("Claude may not change the live plan, this gate or its state. Put plan changes in CURRENT-PLAN-DRAFT.md and ask Cole.")
        if under(path, ALWAYS): return
    plan = load()
    if plan is None: return deny("there is no CURRENT-PLAN.md. Write CURRENT-PLAN-DRAFT.md, show it to Cole, and wait for him to type PLAN GO.") if (tool in EDIT or off_plan_segment(ti.get("command", ""), [], tool == "Bash")) else None
    if not plan["active"]: return
    if tool in SHELL:
        if off_plan_segment(ti.get("command", ""), [], tool == "Bash") is None: return
    if not was_read(sid, plan["hash"]): return deny("read the whole current plan first: " + PLAN)
    if tool in EDIT:
        if under(path, plan["OFF-LIMITS"]): return deny("OFF-LIMITS in Cole's plan: " + path)
        if not under(path, plan["ALLOWED"]): return deny("not in Cole's plan: " + path + ". STOP and ask him. Do not look for another way.")
    else:
        bad = off_plan_segment(ti.get("command", ""), plan["COMMANDS"], tool == "Bash")
        if bad: return deny("this command is not in Cole's plan: " + bad + " . STOP and ask him. Do not look for another way.")

def main():
    d = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    ev, sid = d.get("hook_event_name", ""), d.get("session_id", "")
    if ev == "PreToolUse":
        try: pre(d, sid)
        except Exception as e: deny("internal error, change stopped: " + repr(e))
    elif ev == "PostToolUse" and d.get("tool_name") == "Read":
        ti = d.get("tool_input") or {}; plan = load()
        if plan and norm(ti.get("file_path", "")) == norm(PLAN) and not ti.get("offset") and not ti.get("limit"):
            os.makedirs(STATE, exist_ok=True); open(marker(sid), "w", encoding="utf-8").write(plan["hash"])
    elif ev in ("SessionStart", "PreCompact"):
        clear(sid)
        if ev == "SessionStart": context(ev, "Cole's current plan is " + PLAN + ". Read all of it before changing anything. Off-plan = stop and ask Cole.")
    elif ev == "UserPromptSubmit":
        p = (d.get("prompt") or "").strip().rstrip(".! ").upper()
        if p == "PLAN GO":
            if os.path.isfile(DRAFT): shutil.copyfile(DRAFT, PLAN); clear(sid); context(ev, "The draft is now the live plan. Read it before any change.")
            else: context(ev, "There is no draft plan. Tell Cole nothing changed.")
        elif p == "PLAN OFF":
            open(PLAN, "w", encoding="utf-8").write("STATUS: OFF\n"); clear(sid); context(ev, "The plan gate is off until the next PLAN GO.")

if __name__ == "__main__": main()
