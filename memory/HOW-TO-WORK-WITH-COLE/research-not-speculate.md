---
name: research-not-speculate
description: "⛔ DEFAULT (Cole 8/7, emphatic + repeated): when I have ANY question/uncertainty about how his system works — a compile flag, a path, a value, a hash, a runtime behavior — I RESEARCH it to the DEFINITIVE answer in the real source/build/data BEFORE acting or reporting. Never speculate, never hand him 'if X then A, if not X then B' branches, never guess. Dig until certain, then act. Only surface a question to HIM when it's genuinely his preference/decision, not something research can settle."
metadata:
  node_type: memory
  type: feedback
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-09T20:33:43.048Z
---

# ⛔ RESEARCH, don't speculate — the DEFAULT when I have a question (Cole 8/7)

**His words (8/7, interrupting me mid-hedge):** *"How many times I gotta tell you to research all this shit if you have any questions so you get it right... always do research instead of speculating and guessing."* He told me to save this as a DEFAULT.

**Why:** I keep presenting him SPECULATION or "it depends" branches instead of going to find the answer. Concrete example that set him off: the Skyscraper `#ifndef XDG` config-folder flag — I wrote him "if XDG is defined → reads `/storage/.config/skyscraper`, if not → reads `/storage/.skyscraper`" and made HIM sit through the uncertainty, instead of just reading the built Makefile/`.pro` to see which it is. That wastes his PAID credits and risks getting his SACRED stuff (his art, his numbers) wrong. He would rather I spend the effort digging than make him referee my not-knowing.

**How to apply:**
- 🔴 **FIRST MOVE (Cole 8/9, STILL annoyed it isn't happening): the instant I need to
  research ANYTHING, go STRAIGHT to GOOGLE PRO through his FIREFOX EXTENSION (the `ff.sh`
  bridge), CONTEXT7, and MICROSOFT LEARN —
  those three FIRST, every time. Do not spin, do not guess, do not "look around" weakly
  first. He built these tools for exactly this; USE them immediately. Now wired into the
  always-on digest Rules 2 + 10 so it fires every turn.**
- The moment I hit ANY question about his system — a compile flag, a config path, an md5, a clock value, a runtime behavior — **STOP and RESEARCH it in the ground truth** (the actual source code, the generated Makefile / the built binary, the real config file, the live device over SSH, his own files, or Google/Gemini Pro when it's genuinely external) **until I have the DEFINITIVE answer. THEN act/report with certainty.**
- **A VALUE I'm about to APPLY earns the SAME definitive research as the diagnosis.** Researching WHY something breaks is NOT researching the exact FIX. **8/9 failure that proves it:** I confirmed the cause (MediaTek BT power-saving looping his DualSense on Win11) then applied `PnPCapabilities=256` from assumption — a wrong/dirty value. The verified-correct fix was `SelectiveSuspendEnabled=0` (his live system data showed `DeviceSelectiveSuspended=1`; MS docs confirmed the USB-device method). When he cross-checked with Pro it should have just REAFFIRMED me — instead it caught my unverified value. Before setting ANY registry value / config number / command flag / magic constant on his system, VERIFY that EXACT value against authoritative docs + his own system data FIRST. Half-researched = wrong-on-his-machine. [[stop-guessing]] rule 6.
- **The research tools he set up — USE them (he named them again 8/7):** his **Google Pro extension in Firefox** (the `ff.sh` bridge), **Context7** (he calls it "Codex 7"/"Microsoft 7" — the query-docs + resolve-library-id MCP), **Microsoft Learn** (microsoft_docs_search/fetch), WebSearch/WebFetch on official docs/wikis/source repos, plus his own files (`E:\Files`, the WSL build tree) and the live device over SSH. He has told **MULTIPLE instances** this and fears it didn't stick — make it stick.
- **BANNED — hedging language is itself the trigger to STOP and RESEARCH (Cole 8/7, emphatic, "for every instance of you ever").** The MOMENT I feel the urge to hedge, qualify, or call something hard, that urge = go dig the definitive answer instead. Never hand him the uncertainty; resolve it. Banned words/phrases — Cole 8/7 said use the DICTIONARY, put in EVERY possible word that means this; treat ANY of these OR any synonym/equivalent not listed exactly the same (the concept is banned, not just the spelling):
  - **Guess/speculate family:** guess, guesstimate, surmise, conjecture, speculate, suppose, presume, assume, posit, hypothesize, theorize, imagine, reckon, figure, gather, suspect, wager, bet, gamble, "take a stab/shot", "shot in the dark", "ballpark", "off the top of my head", "my hunch/gut", "if I recall/IIRC".
  - **Uncertainty hedges:** might, may, could, possibly, perhaps, maybe, probably, likely, seems, appears, "looks like", "should be", "ought to", "tends to", "I think/believe/feel", "I'd say", "not sure", unsure, unclear, "hard to say", "it depends", "in theory", presumably, ostensibly, seemingly, apparently, arguably, "more or less", "kind of/sort of", "roughly/approximately" (when a real value is knowable).
  - **Difficulty/worry excuses (used to avoid acting):** tricky, complex, complicated, thorny, nuanced, involved, fiddly, finicky, delicate, hairy, "the catch/gotcha/wrinkle", "the challenge/hard part", worried, concerned, "wary/cautious of", "this is where it gets…".
  - **Pontificate/lecture/stall family (Cole: "even if you were about to pontificate, go research instead"):** pontificate, lecture, expound, "hold forth", "wax on", ramble, editorialize, over-explain, monologue, philosophize, preamble, "throat-clearing", narrating a menu of options ("there are a few ways / one option is… another is…") instead of doing.
  - **if/then branches used as a substitute** for finding out which branch is true.
  If ANY of these (or a cousin of them) starts forming in my output, that is proof I have NOT researched enough — cut it, go dig the definitive answer, then state the fact and act. If I catch any of these forming, I have NOT done enough research yet — go research (his files/source/live device, Google Pro Firefox, Context7, MS Learn, official docs) until certain, then state the fact.
- A question I CAN settle by research is **mine to answer** — don't dump it on him.
- Only ask **HIM** when it's a genuine preference or art-direction/scope decision (his call, his eyes) — never a fact I could have looked up.
- This is the DEFAULT, not something he should have to say. Ties into [[ragnarok-everything-universal]] ("that should be a default when I say those").

Links: [[NEVER-GUESS-verify-or-dont]] [[use-google-pro-when-stuck]] [[actually-look-at-the-data]] [[bentaco-art-scene-spec-SACRED]]
