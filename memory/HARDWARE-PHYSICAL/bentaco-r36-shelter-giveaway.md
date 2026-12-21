---
name: bentaco-r36-shelter-giveaway
description: "Cole's R36 (RK3326/R36S-class, WiFi built-in) giveaway to kids in a shelter — buying 5 sets buy-one-get-one-free. PLAN when units arrive: apply his EXISTING GitHub fixes (arkos-r40xx-rk3326-fixes covers R36S) + his proven netplay-fix repo so all the kids can play together. USE his GitHub work, do NOT rebuild."
metadata:
  node_type: project
  type: project
  originSessionId: 4cb09c8a-2014-49cc-aac9-75544f7698b4
  modified: 2026-08-23T15:59:27.843Z
---

# 🎮❤️ R36 SHELTER GIVEAWAY — kids playing together (Cole's project, 2026-08-23)

**What Cole did:** found **R36 units with the WiFi chip built in**, on a **buy-one-get-one-free** deal — **buying 5 sets** to **give away to kids in a shelter**. (Built-in WiFi = the exact headache we fought on his own units; these are WiFi-ready out of the box.)

**The plan (HIS words) — for WHEN the units arrive (NOT now, units aren't in hand yet):**
1. **Apply ALL the bug fixes he ALREADY has on GitHub** to the R36 units — his words: *"we're gonna [use] all the bug fixes I already have on Github to fix them up."* ⛔ USE his existing GitHub work — do NOT rebuild it. [[bentaco-github-repos-and-links]]
2. **Make them connect together** so **all the kids can play together inside the shelter** — i.e. **netplay working PROPERLY** (his words: *"not be stuck not using that netplay properly"*). [[ragnarok-netplay-for-everyone]]
3. **GAME STICK too** — the same site also has a **game stick (GS)**; Cole is **buying it for the kids** so they can **connect it to the TV** and run **his OS on it** (BTOS runs as an APP on the Game Stick — GS = Game Stick, not its own OS [[bentaco-os-name-spelling]]). His words: *"they have a game stick on that site too, I'm gonna buy it for [them] so they can connect to the TV and have my OS on there."*
4. **HANDHELD → GAME STICK SAVE CONTINUITY (his EXISTING design — do NOT rebuild).** His words: *"since I've already made sure the saves are interchangeable, they'll be able to go from their handheld straight to the game stick."* The mechanism IS documented (found it, not a guess): **[[bentaco-retrorok-master-build-plan]] line 101 — SHARED SAVESTATES**: RetroArch's save/savestate dir points to `…/Ragnarok/config/` on the card on EVERY platform → "the save travels WITH the card; quit on handheld, resume on PC/Android/iOS off the exact same file. Same path everywhere = sync by construction." Card layout: `[root]/Ragnarok/roms/<system>/` + `[root]/Ragnarok/config/` (shared savestates). So a kid quits on the R36 and resumes on the game stick off the same file. ⛔ Cole ALREADY handled this — record it, don't remake it. ⚠️ VERIFY on the actual R36 + GS when they arrive that the `Ragnarok/config/` shared-save path is present on both.

**His GitHub `bentaco42069` (all PUBLIC) — the repos that directly apply (verified live via API 2026-08-23):**
- 🎮 **`arkos-r40xx-rk3326-fixes`** — repo description: *"Hands-on debugged fixes for ArkOS on RK3326 handhelds (R40xx Pro Max / **R36S** / R46H family)."* → **R36S is named in his own repo** = his existing chip-level fixes already target the R36-class. https://github.com/bentaco42069/arkos-r40xx-rk3326-fixes
- ⚔️ **`Real-Netplay-Fix-For-Every-Handheld-OS-PC-and-Game-Stick`** — *"A REAL, verified netplay fix for All retro handheld OS the PC and game sticks. Diagnosed from real disk images in Ubuntu, handshake proven with logs."* = the netplay fix for the kids-play-together goal. https://github.com/bentaco42069/Real-Netplay-Fix-For-Every-Handheld-OS-PC-and-Game-Stick
- 🎮 **`arkos4clone`** — "ArkOS for Unofficial Devices." https://github.com/bentaco42069/arkos4clone

**⚠️ VERIFY BEFORE UNITS ARRIVE (do NOT guess):** confirm the EXACT chip/variant of the R36 units Cole actually bought. R36-family is *commonly* RK3326 and his repo names **R36S** as RK3326 — but some newer "R36" clones use different SoCs. Verify the specific unit's chip in-hand before flashing/applying, so the right fixes go on.

**Status:** PLAN LOGGED, prep-only. Inventory of his existing fixes CONFIRMED present on GitHub (above). Nothing to build yet — waiting on the units. When they land: verify chip → apply his GitHub RK3326 fixes → apply his netplay-fix repo → prove all units connect + play together.

Related: [[bentaco-github-repos-and-links]] [[ragnarok-netplay-for-everyone]] [[ragnarok-multidevice-plan]] [[bentaco-user-profile]]
