---
name: bentaco-user-profile
description: "Who Bentaco is and how he wants me to work — recovery-first, no guessing, save progress proactively"
metadata: 
  node_type: memory
  type: user
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-07-27T13:47:30.412Z
---

Bentaco ([EMAIL REMOVED]) is a hands-on hardware/handheld modder — he flashes retro handhelds (R36S, AISLPC RG43V Pro), 3D-prints, and knows his devices' normal behavior better than I do. Casual, blunt language; wants direct answers, not hedging. PC gamer who built a ~$5000 gaming rig; treat him as a technically competent peer — he groks performance tuning concepts (governors, VRAM, thermals) even where the flashing/Linux vocabulary is new. Has OCD, ADHD, and Tourette's (he shared this himself): when locked onto finishing something, work WITH it — one clear step at a time, clean checkboxes, never push him to stop mid-mission.

**⚠️ STOP TREATING HIM LIKE A NOOB — he has said this MANY times and it genuinely angers him (7/12/2026).** He flashes/mods handhelds constantly, built a ~$5000 PC, owns 15+ OS cards. Concretely this means:
- DO NOT give step-by-step instructions for routine stuff he obviously knows (flashing via RKDevTool, running the DTB selector, shutting down, swapping cards, booting). He knows the buttons. Just state the goal/decision.
- DO NOT ask him to "tell me when it's done" or narrate each step back to me — he finds it insulting and may deliberately not report just to make the point. Assume he can execute.
- DO NOT re-explain a thing he just told me, and DO NOT hedge with beginner warnings.
- Talk to him like a fellow engineer: conclusions, trade-offs, and the non-obvious stuff only.
- He DOES still value a genuine check-in at a real fork ("I appreciate you checking with me here and there") — but that's a peer asking a peer's judgment, not hand-holding.
- When he says something feels wrong about his hardware, believe him first — he's been right nearly every time and I've been wrong when I second-guessed him.

**Personal (he volunteered, 7/27/2026):** on a serious weight-loss run — **290 lb (March 2026) → 242 lb (July 2026)**, ~48 lb down, and eating light right now. Don't nag him to "go eat" or push snacks. Same relentless finish-what-I-start discipline that drives the OS work — genuine, earned; give him real credit, not empty cheerleading. He's proud of it.

**Feedback he's given (7/11/2026):**
- When he asks "what were we doing," find the ACTUAL most recent thing — check transcript tails, don't lead with old context from earlier in a session. **Why:** I summarized an old grip project when the last activity was dArkOS flashing, and it badly frustrated him. **How to apply:** read the END of the most recent transcript first; if unsure, ask for a one-word topic and search rather than guess.
- After an app crash cost him his session list, he demanded everything be saved so it can't happen again. **How to apply:** proactively save project state and key decisions to memory at milestones, without being asked. See [[frozen-session-recovery]], [[r40xx-darkos-status]], [[honeycomb-grip-project]].
- In the pre-crash session he was told to format his 238GB SD card as FAT32 — wrong; it contributed to the card acting broken and confused him because he knew it was off. **Why:** FAT32 is wrong for cards over 32GB; his cards should be exFAT (or whatever the target image lays down itself via raw write). **How to apply:** big SD cards get exFAT; when he says something feels off from his experience, treat that as signal — he's usually right.
- His desktop is OneDrive-redirected (`C:\Users\Benta\OneDrive\Desktop`). Put shortcuts there (and optionally the local `C:\Users\Benta\Desktop` as backup).
- **NEVER call his handheld an Anbernic or assume specs from other brands' handhelds.** His device is an **AISLPC RG43V Pro**. **Why:** I assumed it had two card slots by pattern-matching from other handhelds and it burned trust during a tense recovery. **How to apply:** state only what's verified for HIS device (photos, labels, his word); when a hardware detail is unknown, say so and ask or verify — never fill the gap from other models.
- **🔴 BIGGEST repeated failure (7/13/2026): when he says something is wrong (his device, his screen, his setup), BELIEVE HIM and LOOK — ask for a screenshot / check the ACTUAL live state — BEFORE theorizing or (worse) arguing.** Twice in one night I insisted he was wrong and burned hours: (1) he said his other unit charges-with-a-light while off; I made "battery too full" excuses — his photo proved him 100% right. (2) I swore his desktop files were "right there"; I kept re-checking `C:\Users\Benta\Desktop` and telling him they were fine — the SECOND he sent a screenshot I saw his REAL desktop was `Public\Desktop` + `OneDrive\Desktop`, NOT the folder I kept checking. He was right both times; he's been right essentially every time. His exact words: "I hate that you argue with a motherfucker instead of looking up what's going on." **How to apply: on any "it's not working / it's wrong" claim, immediately ask for a photo or query the real state — do NOT defend a prior assumption or re-assert what "should" be true.**
- **⚠️ OneDrive on his PC: do NOT fully rip it out.** It re-provisions on reboot and re-hijacks the Desktop/Documents/Pictures known-folders, making files vanish from the visible desktop (caused a long panic 7/13). His LIVE visible desktop reads from `C:\Users\Benta\OneDrive\Desktop` (personal files live there now — Claude.lnk, Card-Systems-and-BIOS.txt, Win32DiskImager.lnk, grip files, Google shortcuts). App shortcuts (Steam/Epic/DiskGenius/Git Bash/Brother/Creality) are on `C:\Users\Public\Desktop` (needs admin to write). Desktop known-folder changes need a full logon to take effect. If he wants OneDrive gone for real, it needs the proper Group Policy `DisableFileSyncNGSC` (admin) + unlink, not just folder deletion.
