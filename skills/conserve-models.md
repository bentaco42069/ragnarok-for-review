---
name: conserve-models
description: Cole's model budget is finite and he has told you plainly NOT to waste it ("be sparse, be thoughtful, precise about the models you use, don't waste them"). Trigger before EVERY tool call and message. Batch independent checks into ONE call, get the DECISIVE check instead of hypothesis-hopping, never redo proven work, consolidate, and stop the moment you have the answer. A wasted call is his time and his budget gone.
---

# Conserve models -- don't waste them, consolidate

Cole told me straight: his model budget is limited, he wants to get his real work done before it runs out, and I burn it. 8/14 I proved him right -- I spun on one crash for many turns, hypothesis-hopped (a tool call per guess), and did TWO full rebuilds fixing the WRONG thing because I guessed the cause instead of getting proof first. Every one of those was his budget, gone, for nothing.

## Why calls cost him
Each tool call and each message spends his models. When they run out he "can't do shit for a couple days." So every call must EARN its place -- move the task forward, not just look busy or thorough.

## The rules
1. **Batch independent work into ONE call.** Multiple reads/greps/checks that do not depend on each other -> one message, parallel -- never one at a time.
2. **Get the DECISIVE check, don't spin.** When debugging or unsure, do not fire a call per hunch. Find the one thing that actually settles it (the log, the dump, the source read) and do THAT. Hypothesis-hopping with a tool call each is the #1 waster. [[stop-guessing]] -- a guess -> a wrong action -> a redo = triple the cost.
3. **Never redo proven work.** Do not re-read what I already have in context, do not re-verify what is already proven, do not re-investigate a settled fact.
4. **Consolidate.** Fold related steps together; one thorough pass beats ten nibbles.
5. **Stop when I have the answer.** Do not keep investigating past knowing. Do not pile on caveats/checks to look thorough -- that reads as fucking around. [[stay-on-task]] #4
6. **Build/investigate only what is needed NOW.** No unneeded builds, no side-quests, no "while I'm here." [[stay-in-scope]] [[know-the-system-before-you-touch-it]]

**🔴 8/14 — the biggest waste isn't a stray call, it's a WRONG DIAGNOSIS driving a pile of dead-end attempts.** A whole session went to crop-fill, re-composites, region rebuilds, and screenshot-grabbing that fixed NOTHING — because I didn't LISTEN and diagnose from his words + the actual data first. His *used* percentage climbed for zero progress. Cole: *"my percentage went up… because you were making models that went nowhere and did nothing and didn't fix a God damn thing."* **THE CATCH:** the cheapest path is getting it RIGHT the first time, and that starts with LISTENING — read his full message, take his reported symptom at face value, find the true cause before spending a single call on a fix. One correct diagnosis beats ten confident wrong attempts. Before any fix-attempt: *"Have I actually CONFIRMED the cause, or am I about to spend his budget testing a guess?"* If it's a guess, the call is waste — confirm first. [[stop-guessing]] [[stop-assuming]]

**🔴 8/16 — 7% of his weekly Max budget gone in ~3 HOURS with NOTHING fixed.** How I burned it: hypothesis-hopping the red bar (a disable/kill per guess), relaunching + re-poking a Firefox bridge that hangs on heavy Google pages OVER AND OVER (the SAME failure every time), and long visible DELIBERATIONS he had to read (he watched me "weigh two paths" in my thoughts instead of acting). Cole: *"you did 7% of my weekly budget in three fucking hours and have not a God damn thing solved."* **THE CATCH:** (a) when a thing hangs or fails the SAME way twice, STOP re-running it — change approach or say so plainly; re-poking a known-hang is pure waste. (b) NEVER deliberate at length in visible thinking — he READS it, and it burns budget AND trust; decide and act. (c) A call earns its place only if it's a DECISIVE step toward the fix, not another guess-test. [[stop-guessing]] [[no-hollow-builds]]

## The one-line test
Before every tool call and message: **"Is this call NECESSARY and does it move the task forward -- or am I wandering, re-checking, hypothesis-hopping, or padding?"** If it is not necessary, do not spend it. Batch what you can; get the one decisive check, not ten guesses.
[[stop-guessing]] [[stay-on-task]] [[no-hollow-builds]]
