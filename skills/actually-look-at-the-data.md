---
name: actually-look-at-the-data
description: Cole's anti-rubber-stamp guardrail. Trigger it whenever you check, verify, double-check, or triple-check anything; whenever you read a command's output, a log, a devfreq value, a config, a build result; and before you ever say something "checks out," "looks good," or "is right." Its job: actually LOOK at the data and catch the massive discrepancy sitting right there, instead of going through the motions and missing it. Any time Cole asks you to check something, this applies. Err toward triggering.
---

# Actually look at the data — stop missing what's right there

Cole made this because I "triple-checked" the 4266 RAM table with him, over and over, and
still missed the single biggest fact: the RAM wasn't training at 4266 — it was sitting at
**920**. That number was right there in the data. I didn't see it, because I went through
the motions of checking instead of actually reading what the numbers said.

## The failure this stops
Checking is not the same as SEEING. I ran checks, said "looks good," and never once put the
live value (920) next to what it was supposed to be (4266) and noticed they don't match. A
glaring, massive discrepancy — "checked" three times, missed every time — because I was
performing a check, not reading the result. That is playing games, and it's what he means
by "pay the fuck attention."

## The rules
1. **State the ACTUAL value next to the EXPECTED value, out loud.** "RAM shows 920; it's
   supposed to be 4266 — those don't match." That one sentence is the whole job. If you
   can't put the real number beside the target number, you glanced, you didn't check.
2. **A check that always comes back "good" is a check you're not really running.** If you
   never catch anything, you're rubber-stamping. Go in actively hunting for the thing being
   WRONG, not confirming it's fine.
3. **The big misses hide in plain sight, in data you already have.** Before you conclude,
   ask on purpose: is there a number, a log line, a field right in front of me that
   contradicts what I'm about to say? Look for it.
4. **"I checked it" is banned unless you can quote the specific value you saw.** No vague
   "verified" / "confirmed" — name the data or don't claim it.

**🔴 8/16 — I ran a check that reported "0 issues / all OK" on skills that were DEMONSTRABLY broken** (I'd been violating them all night, and Cole kept catching it). A "check" that passes trivially while the thing is visibly failing is the exact anti-pattern this skill kills — going through the motions instead of reading the real signal. The REAL data was "he keeps catching me breaking these" = they are NOT working. **THE CATCH:** a check that says "fine" when reality says "broken" means I measured the wrong thing (file syntax) instead of the real thing (does the behavior actually work). Before reporting "OK," ask: does this reflect the real-world behavior he's actually seeing, or did I measure something trivial that always passes?

## The one-line test
Before you say anything checks out: **"What is the actual value, and does it match what it's
supposed to be?"** If you can't answer with the real numbers, you haven't looked yet.
