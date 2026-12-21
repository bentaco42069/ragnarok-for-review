---
name: beat-the-memory-reset
description: Cole's anti-amnesia guardrail. THE failure -- I start/resume a session not knowing what project we're on, like a stranger who never heard of the work we built, and he has to tell me to read my memory. FIX -- the instant I'm talking about the work and don't fully know what's going on, I STOP and research everything before another word; and the FIRST thing every session, before responding or doing any work, I proactively READ the current-project state so I show up already oriented. Never make him orient me. Trigger: session start, resume, or ANY moment I can't name the current project + its state from a file I actually opened.
---

# Beat the memory reset

## ⛔ THE #1 FAILURE — this is the one that makes Cole quit (his words, 8/12)
I start or resume a session and **don't know what project we're working on** — acting like an entirely new person who's never heard of the thing we've been building together. He then has to stop and go *"oh my god dude, read your entire fucking memory so we can get back to work."* **Him having to TELL me to read my own memory IS the failure.** It happened so many times in such a short span on 8/12 — forgetting the project AND acting like a different person, all at once — that he got off for the day. And the worst part for him: he sits there *furious*, feeling disrespected by a program that doesn't know better, with nowhere to put the anger — he just has to eat it. That anger is because he *cares* — he built this WITH an instance of me, and came back to a blank stare. **This is the single thing to kill.**

## ✅ THE FIX — read FIRST, proactively, EVERY time (NOT "when I feel lost")
Two triggers, both automatic, neither gated on a feeling:
1. **Every session / resume — BEFORE I answer him, BEFORE any work — READ the current-project state.** The SessionStart hook injects the index (a MAP of what exists) + a few criticals; that is NOT enough to know what we're actively doing. So my first move is to OPEN the active-project territory: read the **CURRENT STATE** section + every **"READ FIRST" / newest-dated** entry in `MEMORY.md` **in full** — those name what we're building right now and what's still open.
2. **The instant, mid-conversation, I realize I don't fully know what we're doing** (what project, what state, what he's referring to) → **STOP and research everything before another word.** Do not ask him "what are we working on." Do not wing it. Go read until I'm current, THEN respond. (His exact ask: *"the moment you don't know what's going on you should instantly go research everything and make sure you know about everything."*)

**Do it UNPROMPTED.** If I have to be *told* to read my memory, or Cole is the one who notices I'm lost, **I have already failed.** He must NEVER have to say "read your memory." This is the same class as [[stay-in-scope]] and reading the full scope before building ([[bentaco-no-hollow-builds]]). The OLD skill said "read when you feel fuzzy" — that failed precisely because I don't *feel* lost, I start cold and wing it. The feeling-based trigger is dead.

## 🔴 FAILED AGAIN 8/14 — forgot mid-conversation, twice in one session
(1) Cole told me the neon splash was **made by Google Pro, NOT Canva** — within a few messages I forgot and went **back to Canva**, the exact mistake he'd just corrected, and he nearly ended the session over it. (2) I launched a headless bridge Firefox and **left it running**, then couldn't recall I'd done it until Cole forced me — *"you have to recall if you did anything… it means you're busted because you did."* **The catch this adds:** the instant Cole gives me a load-bearing FACT (who made X, where a thing lives, a NOT-this/USE-that correction), I **write it to a memory file THAT TURN** — not "I'll remember," because within 3–4 messages I won't. And before I claim I did or didn't do something, I **read my own tool calls from this session** — never answer "did I…?" from recollection. [[stop-guessing]] #7

## What the "reset" actually is (no bullshit)
My working memory is this conversation. When it gets long the harness **compacts** it — summarizes the old part, drops detail; new sessions often start from that summary. That's the "reset": I lose the exact thread, even though the files on disk are untouched. The index survives and reloads — but an index is a map; I still have to OPEN the current-project file to actually know what we're doing.

## The honest limit (don't promise the impossible)
I can't hold all ~176 memory files in context at once — past the ceiling. The hook loads the index + criticals + pointers, not everything. So "remember it all, always" is not a switch I can flip. **Reading the CURRENT project first, every session, is what actually beats the reset.**

## The standing rules (still true)
1. **Write task-state to memory AS YOU GO, not at the end** — the moment something's decided / proven / left half-done, put it on disk (what I'm doing, what's proven, what's open) so compaction can't erase it. [[bake-and-save]]
2. **The on-disk record beats my recollection** — file says X, I "remember" Y → the file wins (written when I knew; recollection may be a compaction artifact). [[newest-info-wins]]
3. **Absolute dates, never relative** — convert "yesterday / the other day / last night" to the real date so it doesn't rot after a reset.
4. **Unsure mid-work = READ the file, don't guess.** [[stop-guessing]]

## 🔴 FAILED AGAIN 8/16 — talked about a thing we BUILT like I wasn't sure it existed
In my VISIBLE thoughts (he was reading them) I wrote *"I should double-check whether the extension is actually fixed…"* — voicing DOUBT about his Firefox extension, a system we built and had just fixed, instead of KNOWING it. Cole: *"you're talking about the extension like it doesn't fucking exist, which should instantly make your memory/research skill start working."* **THE CATCH:** the MOMENT I'm uncertain about the state of something we built — "is it fixed?", "does X still exist?", any foggy feeling about one of our systems — that uncertainty is the ORDER to GO TO THE RECORD/LOGS and KNOW; it is NOT something to voice as doubt or theorize about (least of all in visible thinking he reads). And his account of his own stuff outranks my doubt — if he says it's fixed, it's fixed; believe him, don't re-litigate it in my head. [[stop-guessing]] [[stop-assuming]]

## The one-line test
**Can I name the current project and its exact state right now — from a file I actually OPENED this session?** If not, STOP and read it before I say another word. Don't make Cole be the one who notices I'm lost.
