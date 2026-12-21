import json,os,shutil,subprocess,sys
here=os.path.dirname(os.path.abspath(__file__)); sb=os.path.join(here,"sandbox")
shutil.rmtree(sb,ignore_errors=True); B=os.path.join(sb,"ragnarok-bible"); H=os.path.join(sb,"hooks"); W=os.path.join(sb,"work")
for x in (B,H,W): os.makedirs(x)
src=open(os.path.join(here,"plan-gate.py"),encoding="utf-8").read(); old='r"C:\\Users\\Benta\\.claude"'
assert src.count(old)==1; gp=os.path.join(H,"plan-gate.py"); open(gp,"w",encoding="utf-8").write(src.replace(old,"r"+json.dumps(sb).replace("\\\\","\\")))
PLAN=os.path.join(B,"CURRENT-PLAN.md"); DRAFT=os.path.join(B,"CURRENT-PLAN-DRAFT.md")
n=[0,0]
def run(ev,tool=None,inp=None,**k):
    d={"hook_event_name":ev,"session_id":"T1",**k}
    if tool: d.update(tool_name=tool,tool_input=inp)
    r=subprocess.run([sys.executable,"-I",gp],input=json.dumps(d).encode(),capture_output=True)
    assert r.returncode==0,r.stderr.decode()
    return "DENY" if b'"deny"' in r.stdout else "ok"
def t(name,want,got): n[want!=got]+=1; print("PASS" if want==got else "FAIL",name,"->",got)
E=lambda p:run("PreToolUse","Edit",{"file_path":p}); S=lambda c,tool="PowerShell":run("PreToolUse",tool,{"command":c})
R=lambda **k:run("PostToolUse","Read",{"file_path":PLAN,**k})
a=os.path.join(W,"a.txt"); no=os.path.join(W,"secret","x.txt"); out=os.path.join(sb,"other","b.txt")
t("no plan: edit","DENY",E(a)); t("no plan: look","ok",S("Get-ChildItem C:\\")); t("draft always writable","ok",E(DRAFT))
open(DRAFT,"w").write("# Plan\nSTATUS: ACTIVE\nALLOWED:\n- "+W+"\\\nOFF-LIMITS:\n- "+os.path.join(W,"secret")+"\\\nCOMMANDS:\n- python C:\\t\\test.py\n")
run("UserPromptSubmit",prompt="looks fine, PLAN GO maybe"); t("loose words do not approve",False,os.path.exists(PLAN))
run("UserPromptSubmit",prompt="Plan go."); t("PLAN GO approves",True,os.path.exists(PLAN))
t("unread: edit","DENY",E(a)); t("unread: command","DENY",S("python C:\\t\\test.py")); R(limit=1); t("partial read does not count","DENY",E(a))
R(); t("read: on-plan edit","ok",E(a)); t("off-plan edit","DENY",E(out)); t("off-limits edit","DENY",E(no)); t("dot-dot escape","DENY",E(W+"\\..\\other\\b.txt"))
t("daily log","ok",E(os.path.join(B,"DAILY-LOG.md"))); t("current state","ok",E(os.path.join(B,"CURRENT-STATE.md"))); t("other bible note","DENY",E(os.path.join(B,"DECISIONS.md"))); t("budget override","DENY",E(os.path.join(H,".budget-override"))); t("live plan locked","DENY",E(PLAN)); t("gate locked","DENY",E(gp)); t("state locked","DENY",E(os.path.join(H,".plan-state","T1.read")))
t("planned command","ok",S("python C:\\t\\test.py"))
for c in ["python C:\\t\\other.py","python C:\\t\\test.py; Remove-Item C:\\x","Set-Content C:\\x 1","echo hi > C:\\x","Remove-Item -Recurse E:\\roms","Move-Item E:\\roms F:\\","robocopy C:\\a E:\\roms /MIR","[IO.File]::Delete('C:\\x')","Get-ChildItem C:\\x | ForEach-Object { Remove-Item $_ }","Get-ChildItem C:\\x | ForEach-Object { $_.Delete() }","wsl ls","git commit -m x","git checkout .","& 'C:\\x.exe'","echo $(Remove-Item C:\\x)","iex 'rm x'","$p='C:\\x.exe'; & $p",". C:\\x.ps1","Get-ChildItem C:\\x | ForEach-Object Delete"]: t("cmd "+c,"DENY",S(c))
for c in ["sed -i s/a/b/ f","python - <<EOF\nopen('x','w')\nEOF","cp a b","cat > f","ls && rm -rf /x","find . -delete","tee f","\"rm\" -rf /x","\"/x/run.sh\"","$CMD -rf /x"]: t("bash "+c.replace("\n"," "),"DENY",S(c,"Bash"))
for c in ["Get-Content C:\\a.txt | Select-Object -First 5","git status --short","ls C:\\ 2>$null","Get-ChildItem C:\\x | Where-Object { $_.Name -match 'a' }","Get-ChildItem C:\\x | Sort-Object Length | Format-Table"]: t("look "+c,"ok",S(c))
run("PreCompact"); t("after compaction","DENY",E(a)); R(); t("re-read","ok",E(a))
run("SessionStart",source="resume"); t("new session","DENY",E(a)); R()
open(PLAN,"a").write("\nnew line\n"); t("plan changed, must re-read","DENY",E(a))
run("UserPromptSubmit",prompt="PLAN OFF"); t("PLAN OFF","ok",E(out))
print("passed",n[0],"failed",n[1])