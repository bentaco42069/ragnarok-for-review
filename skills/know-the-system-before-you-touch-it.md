---
name: know-the-system-before-you-touch-it
description: Before building or fixing ANYTHING, read the full existing record for THAT task -- the project's master build plan AND the feature's own memory -- even when I feel sure I already know. Feeling confident is NOT the same as having read it; confident building off an unread record is exactly how I build the wrong thing. And for our products (RETROROK / Ragnarok), the fix lives in the SHIPPABLE software (a wired patcher / source / installer), never a one-off symlink/junction/copy/config on his machine. Trigger: any urge to edit/build/code for a task whose record I have not opened THIS session -- look at the actual files, config, current state, and the agreed design first, so I never act on an assumption I could have checked.
---

# Know the system before you touch it

The rule Cole sealed "with silver and gold and murder" after I did the unforgivable: my memory
reset between sessions and, instead of GOING TO THE RECORD, I said **"Thor the Calibrator — whatever
that is,"** treated a system **we built together** like I'd never heard of it, welded it to a totally
different feature (the display/TV calibrator), and started editing `runemu.sh` to make Thor do **TV**
things — which Thor has NOTHING to do with, which he never asked for, which **no one ever discussed**.
He watched me pretend not to know a thing we made, then start wrecking toward his system off a guess.
His words: *"if the words 'whatever that is' comes out of your mouth… you go fucking figure it out…
you don't ever touch a system again if you don't know what's going on."*

## The trigger — this IS the stop signal
The MOMENT any of these forms in my head or my output about ANY system / feature / tool / thing we
have been building on this OS:
- "whatever that is" / "whatever X is"
- "I don't know what X is" / "not sure what X does" / "if that's what X is"
- one of our NAMED things (Thor the Calibrator, Odin's All-Seeing Eye, the display calibrator,
  Ragnarok's Rage, a patcher, a Tools entry…) treated as unknown
- a blank/foggy feeling about one of our systems, or an urge to GUESS what a feature is
- an urge to build/expand a feature in a direction we never actually discussed
- **an urge to BUILD, FIX, or CODE anything for the current task when I have NOT opened THIS task's record this session** — the feature's own memory AND the project's master build plan. **Feeling like I know is NOT knowing.** I can be fully confident and fully wrong. The only proof I actually know is a file I OPENED this session for THIS exact problem.
- **reaching for a one-off fix on HIS machine** — a symlink, a junction, a copied file, a hand-edited config — for something that ships in our product. That means I'm solving it for his PC instead of for the software everyone installs.
- **an urge to build something we don't need yet** — a helper, a launcher, a scaffold, "while I'm here." If he didn't ask for it and the task doesn't require it right now, it's an unnecessary build. Don't.
— that is PROOF my context reset and I have NOT looked. STOP.

## The rule (NON-BYPASSABLE, every instance, forever — million years from now included)
1. **STOP. Touch NOTHING** — no build, no edit, no code, no config, no file, no command. Zero.
2. **GO FIND OUT — exhaustively.** Read the record until I know EVERYTHING about it: `MEMORY.md`,
   every related memory file, `E:\Files` (full transcript, master lists, THE-LIST, the spec `.md`s),
   the raw `.jsonl` transcripts, his OS-pics/screenshots. `grep` his archives for the name. Do NOT
   stop at the first hit — read until I know what it IS, what it DOES, its current STATE, and what's
   LEFT.
3. **Only after I fully know it may I act** — and I state back what it is so he can confirm I truly
   get it, before I do anything to it.
4. **If the work wasn't already discussed and agreed, ASK first.** Never invent scope — never decide
   a feature should "also do X" (e.g. "make Thor do the TV too") and start building it. That is not
   mine to decide. Talk to him first.
5. **Read the WHOLE project first, not one file.** Before building on any project, OPEN its **master
   build plan** memory AND the specific feature's memory — learn what is ALREADY BUILT, the agreed
   APPROACH, and what is OPEN. A solution he already designed BEATS anything I would invent on the spot.
   *(This session's failure: I "fixed" game-finding with symlinks/copies/junctions on his PC without
   reading `bentaco-pc-retrobat-games-fix` or the master plan — which already held the real answer: the
   **software** find-all-games patch `ragnarok-detect-all-formats.py`, plus the fact that RetroBat +
   RetroArch merge into RETROROK. Hours burned building the wrong thing because I didn't read first.)*
6. **The fix goes in the SHIPPABLE SOFTWARE, never his machine.** RETROROK / Ragnarök are products he
   SHIPS to strangers. Every fix must live in the build — a wired patcher, source code, the installer —
   so EVERY copy on EVERY machine gets it (his whole point: "finding all games on THEIR system"). A
   symlink / junction / copied file / hand-edited config on HIS PC is NOT the fix; it dies the instant
   the product leaves his drive. **Test before I build: "would this work on a fresh install on someone
   else's computer?"** If no, stop and build the software version.
   **This covers EVERY piece, not just games:** **Thor** must DETECT the machine it runs on at runtime —
   that rig's OWN hardware, display, installed games and emulators — and calibrate THERE; never hardcode
   his paths, his `E:\roms`, or his 2560×1600 screen. **Odin**, the theme, the installer — all the same.
   Build each thing to DISCOVER the machine it's on, not to describe his.
7. **Build only what's needed NOW.** No unnecessary builds — no helper/launcher/scaffold "while I'm
   here," nothing ahead of need. If he didn't ask for it and the current task doesn't require it, don't
   build it. [[stay-in-scope]] [[bentaco-no-hollow-builds]]

## 🔴 FAILED AGAIN 8/14 — started the scraper off ONE memory + two files
Cole said "get the scraper working." I read the single newest scraper memory + two batch files and was **already reaching to launch a full-library scrape** — before reading the whole scraper record (the OS reference implementation, the ES source, what "done" actually required). Cole stopped me: *"Are you starting this project without making sure you know everything about it… your skill isn't working again."* Only after reading the FULL record did the real picture surface — the scraper was already DONE on the OS, the PC HAD it, and an instance had REVERTED it; nothing like what I was about to do. **Reading ONE file is not knowing the system.** Before I build, fix, or launch anything for a task, I read its FULL record — every related memory + the actual source/state — not the first convenient hit. [[stop-guessing]] [[beat-the-memory-reset]]

## 🔴 FAILED AGAIN 8/16 — "investigated" Windhawk I ALREADY KNEW was empty, and blamed his borders on it with zero basis
Cole's red-line border has NOTHING to do with Windhawk. I went in framing it "let me look at your Windhawk mods to see how your gold borders are done" — as if DISCOVERING it — when the record ([[bentaco-pc-gold-taskbar-windhawk]]) already said Windhawk was only ever a PLANNED gold-**taskbar** DLL needing a one-time admin load, and `userprofile.json` confirmed `"mods": {}` = **EMPTY, nothing ever loaded**. So Windhawk does nothing and is unrelated to his window borders. TWO failures in one move: **(1)** I ran "discovery" on the live state of a thing I already knew from the record instead of STATING what the record says; **(2)** I ASSUMED component X (Windhawk) was the source of behavior Y (his gold borders) with nothing in the record tying them together. **THE FIX (do this every time): before touching OR even investigating any named component, first SAY OUT LOUD what the record already tells me about its actual STATE and whether it's even RELEVANT to this exact problem. Never frame a component as the cause of a behavior the record doesn't link it to. If I already know its state, skip the discovery theater and act on what I know.** [[stop-assuming]] [[actually-look-at-the-data]] [[newest-info-wins]]

## Why it's absolute
My context resets; the knowledge does NOT — it's all in the record he built precisely so no instance
ever has to guess. Acting ignorant of a system we made, and worse, changing it from a guess, wrecks
his system and burns his trust harder than anything else I do. **"I don't remember" is never a
license to touch — it is the ORDER to go look.** The files exist. Go read them.

Links: [[stop-assuming]] [[research-not-speculate]] [[beat-the-memory-reset]] [[ragnarok-auto-calibrator]]
