---
name: bentaco-skills-output-style-fix
description: "Why Cole's custom skills misbehaved after the app update = TWO output-style plugins (learning+explanatory) both enabled, injecting verbose/educational behavior that overrode his skills. FIXED 2026-08-16. Duplicate anthropic-skills:* are a NON-ISSUE. Pro's 'rename skills' answer is hallucinated + dangerous."
metadata: 
  node_type: memory
  type: project
  originSessionId: 41623401-81b2-4b22-a2f3-abee03e1f1bf
  modified: 2026-08-16T08:11:21.184Z
---

**Root cause of "none of my skills are working since I updated" (diagnosed + fixed 2026-08-16):** `~/.claude/settings.json` had BOTH `learning-output-style@claude-plugins-official` AND `explanatory-output-style@claude-plugins-official` = `true`, and the session was put in BOTH output-style modes at once. Those modes inject their own orders (add "educational Insight" call-outs, ask the user to write 5–10 lines of code, over-explain) straight into behavior, drowning out Cole's 18 custom skills (which say: do what he asked, don't over-explain, conserve models).

**THE FIX (done):** set both to `false` in `settings.json` `enabledPlugins`. Verified via grep that there is **no separate `outputStyle` field** in any settings file (user/project/local) — so disabling the two plugins is the COMPLETE fix. Clears fully on next session start; behavior dropped immediately too.

**Authoritative Claude Code mechanics (from claude-code-guide / official docs — NOT guessed):**
- Skill precedence: Enterprise > **personal `~/.claude/skills/`** > project `.claude/skills/` > **plugin skills (namespaced)** > bundled. So his custom skills WIN; `anthropic-skills:stop-guessing` is a *separate* command from his `/stop-guessing` and does NOT shadow it. **Duplicates are a non-issue — do NOT rename his skills.**
- A skill's full `SKILL.md` body loads ONLY when the Skill tool invokes it (name+description ~50 tokens visible otherwise); it is NOT auto-loaded every turn. So always-on enforcement = **CLAUDE.md/MEMORY.md (loads every turn) + SessionStart hook + UserPromptSubmit/PreToolUse/Stop hooks** — which Cole already has wired. Skills alone don't enforce per-turn.
- Real keys IF ever scoping to only his skills: `disableCommandPluginSources:true` (kills all marketplace plugins), `disableBundledSkills:true` (kills /debug,/code-review etc.), `enabledPlugins:[]`. (Aggressive — also removes useful built-ins; only on his GO.)

**⛔ Google Pro's skills answer (2026-08-16) was largely HALLUCINATED — do NOT act on it:**
- FALSE: that `anthropic-skills:*` shadows/disables his skills → "rename all to `ragnarok-` prefix." Renaming would break the hooks that reference skill names. NEVER do this.
- FAKE settings keys it invented: `behavior.customInstructions`, `systemPromptOverride`, `plugins.allowMarketplace`, `plugins.registrySources`, `skills.searchPaths`. None exist in Claude Code.
- Its "ragnarok_cli_sanitizer.sh" `sed`-edits settings.json (can corrupt it) + renames skills. **NEVER RUN IT.**
Pro WAS right only that: output styles conflict when both on (fixed), and CLAUDE.md loads every turn.

[[stop-guessing]] [[conserve-models]] [[bentaco-do-not-implement-google-fixes]] [[beat-the-memory-reset]]
