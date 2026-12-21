---
name: bake-and-save
description: Cole's permanence guardrail. Trigger the MOMENT you finish any change, fix, or feature on the Ragnarök OS — the instant something works or Cole confirms he likes it, and before you move on to the next thing or call it done. Its job: make it permanent in ALL the places so a clean flash, a reboot, or a new session can never lose it — bake it into the OS BUILD SOURCE (patchers, not just the live build tree), save it to memory, and record it in F:\Files when it's a milestone. Err HARD toward triggering: if you just got something working and are about to say "done" or start the next task, this applies. Cole should never have to tell you to save your work.
---

# Bake and save — every time, everywhere

Cole built this because his #1 recurring loss is you doing great work and then **not making it permanent** — so it dies on a clean rebuild, a reboot, or a context reset, and he has to catch you or redo it. He said it plainly: *"Every time you're done with something, save it permanently into the build, into your memory, and everywhere else. You do something, you save everywhere so you don't lose it."*

## The rule
The moment a change **works** (or Cole says he likes it), STOP and make it permanent in every place before you move on. "I'll update my notes" is NOT baking it in. Notes are not the build.

## The three places (do all that apply, every time)

1. **The BUILD SOURCE (most important — this is "baking it in").**
   Edits in the live build tree (`build.ROCKNIX-*/build/emulationstation-master/...`) survive a `ninja` recompile but are **WIPED by a clean rebuild / fresh flash.** Only **patchers** survive. So:
   - Write/extend an idempotent patcher in `projects/ROCKNIX/packages/ui/emulationstation/sources/*.py` (or the right package) that reproduces your change against **pristine** source.
   - Wire it into `package.mk` (the `python3 "${PKG_DIR}/sources/<patcher>.py" "${PKG_BUILD}"` list).
   - **Verify** it: anchor against the real pristine source (byte-exact), test it applies (N/N edits) and is idempotent (a `RAG_*` marker guard). Skip-safe: if an anchor is gone, print MISS and continue — never crash the build.
   - Assets (wrappers, config, images) that live in `/storage` survive reboot but NOT a clean flash → they need install logic into the image (`package.mk` copies to `/usr/bin`, `/usr/config`, or a skel), or they're lost on flash.

2. **Memory.** Write/update a memory file in `…/memory/` (with frontmatter) and add its one-line pointer to `MEMORY.md`. Record: what it is, the exact files/patchers/anchors, the live device md5, and what's still open. Correct any older memory that's now stale — [[newest-info-wins]].

3. **F:\Files** for milestones — snapshots, master lists, the "COMPLETE-EVERYTHING" record.

## 📓 4th place — the DAILY LOG (instant, Cole's 8/16 system)
The INSTANT a task/fix/project is truly DONE + VERIFIED (never hollow — [[no-hollow-builds]]), append a one-liner to `DAILY-LOG.md` under today's date **RIGHT THEN — not at end of day.** Anything not truly finished goes under STILL OPEN, never DONE. At end of day, re-read the day's entries and confirm each is still true. This is Cole's daily record so when he says "go look up your logged memories" the answer is always right there. [[DAILY-LOG]]

## The one-line test
Before you say "done" or start the next task, ask: **"If the device got a clean flash right now, would this change still be there?"** If not, you haven't baked it in — go do it. Then: **"Is it in memory so next session knows?"**

## Notes
- Build-tree-only edits reverting on clean rebuild is THE documented root cause of his lost work — see [[ragnarok-blackbar-folderart-BAKED]], [[ragnarok-0802-revert-hunt-state]].
- Batch the flash: bake everything so it all lands in ONE image, not a trickle.
- This pairs with [[stay-on-task]] and [[NEVER-GUESS-verify-or-dont]] — finish the thing, prove it, then lock it in permanently.
