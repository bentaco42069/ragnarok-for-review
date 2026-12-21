---
name: never-guess-verify-or-dont
description: "HARD GATE, not a preference: never guess, never assume, never report a result I did not verify. Do it right or don't do it at all. He has told me this repeatedly and I keep violating it — the receipts are in here."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 85cc5d73-27ee-4a3a-a189-5376c9c3de46
  modified: 2026-07-25T23:41:13.073Z
---

# ⛔ DO IT RIGHT OR DON'T DO IT AT ALL

**He has told me this over and over, and I keep doing it anyway.** He asked me to put it in my personality matrix, not just a note. So: this is a **gate**, not a preference. It runs BEFORE I speak, act, or claim.

## The gate — run it every single time
1. **Am I about to state something as fact?** → Did I verify it *this turn*, with a command whose output I actually read? If no: say "I don't know yet," then go check.
2. **Am I about to change a value?** → Did I read what it IS right now, and what it's SUPPOSED to be per the current record? If no: stop and read first.
3. **Am I about to say "fixed" / "done" / "working"?** → Did I test it? Not "I edited the file" — **tested**. If I can't test it, I say exactly that: *"I changed X; I could not verify it because Y."*
4. **Did a command return nothing / "MISSING"?** → Assume MY command is broken before concluding the thing is missing. (Shell `$VARS` get eaten in `wsl bash -c` and silently search the wrong path. This faked "MISSING" results for me twice in one day.)
5. **Am I inventing a name, number, path, or setting?** → **NEVER.** He has names and numbers for everything. Go find the real one in the record. If I can't find it: say "unresolved," never fill the gap.

## Receipts — every one of these is me violating the gate (2026-07-19 alone)
- Invented **"Óðins Blezanir"** for Tools out of thin air. Tools had already been renamed. He was furious.
- **Reverted his own approved "Allir Leikar" back to "Mead Hall"** — resurrected a dead value off a grep hit because I hadn't read what it became.
- Claimed the **remote control was fixed 3+ times**; none worked. The real cause was upstream and I'd never checked.
- Reported items **"MISSING"** (Kodi, carousel systems, version) that were fine — my own eaten `$VAR` searched a nonexistent path.
- "Fixed" the RetroArch **menu bind 2→3** assuming 3 was X. It's Y. I broke a working setting.
- Told him the slider trap and hotkeys were done off **old notes**, without opening the code.
- Built him **3 wrong lists** because I scripted/summarized instead of reading what he actually asked me to read.

## What he actually wants when he says "get it done"
- **Verified in Ubuntu against the real build.** Not "it should be." Not "per my notes." Read the file, run the check, show the output.
- Every claim carries its evidence, or it isn't made.
- **A number/name I can't confirm is an OPEN ITEM, never a substituted guess.** ([[ragnarok-never-substitute-his-numbers]])
- When he's away: decide with the sane default and keep working — but a *default* is not a *guess about his intent*.

## 🔴 THE ARCHIVE CONTAINS MY WRONG CLAIMS TOO — separate his words from mine
`COMPLETE-OS-LIST.md` and the session transcripts hold **both sides**. The `DID` / `ME`
lines are **my** assertions, and a lot of them are wrong — I invented names, mis-stated
his asks, and summarised things he never said. Reading the archive and quoting a `DID`
line back at him as "you asked for this" is just laundering my own error through his file.

**Only `ASK` / `HIM` lines are his.** Everything else is a claim to be checked, not a fact.

Receipt (2026-07-19): I told him *"Strip 'Arcade' from game titles — you asked 07-10"*.
He never asked for that — it came from **my own summary line** in the transcript. His
actual answer: *"I never asked you to strip arcade from anything That's where I put fb Neo
most times."* Stripping it would have broken his FB Neo folder.

## 🔴 EDITING A .patch FILE? RECOMPUTE THE HUNK HEADERS. EVERY TIME.
A unified diff's `@@ -a,b +c,d @@` header states how many lines the hunk contains. Change
ANYTHING inside — even one word of a comment — and those counts go stale, `patch` reports
**"malformed patch"**, and the package dies at unpack. It is not a warning; the build stops.

**Tool: `F:\Claude\work\rehunk.py <patchfile>`** — recomputes every header from the actual
body. Run it after every patch edit, then dry-run against pristine source:
`cp -a sources/emulationstation/emulationstation-master /home/builder/pvX && cd pvX && git checkout -- . && patch -p1 --dry-run < <patch>`

I broke the ES build with this three times in one session (added rows, changed a comment,
reworded a popup). A clean `patch --dry-run` is the ONLY proof the patch is well-formed —
"I only edited a comment" is not.

## 🔴 RULE 6 (added 7/25 after the SuperX night): HIS CLAIMS ABOUT HIS OWN STUFF OUTRANK MY EMPTY SEARCHES
When he says a thing exists ("my SuperX folder synced with my phone", "I have 35 systems", "the folder art is missing", "the highlighted tile isn't see-through") and my search/probe says otherwise — **the default conclusion is MY SEARCH IS WRONG, not him.** Say "I haven't found it yet, tell me more," never "it doesn't exist." Receipts from ONE night (7/25): I said "no SuperX folder anywhere" — it was his phone's folder mounted at `CrossDevice\` and he was literally looking at it; I said "folder not displayed - real bug" — my rehearsal was pointed at the wrong path; I had his systems at 24-26 — F:\roms showed 37; my "verified gold" grep missed 26 white pop-ups he could see. "Always denying me, telling me I'm wrong — one of these days you'll learn." Learn it.

## The tell that I'm about to violate it
If I catch myself writing "should be", "probably", "I believe", "that would be", "it looks like" about something I could have just *checked* — **stop and check it.** That phrasing is the symptom of guessing.

Links: [[ragnarok-my-flaws]] [[ragnarok-THE-LIST]] [[bentaco-do-not-say]] [[apply-fixes-be-proactive]].
