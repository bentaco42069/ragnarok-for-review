# Memory Index
<!-- Full detail in linked files + E:\Files\Claude-Memory-Archive\memory-full-archive-20260809.md -->
<!-- ⛔ STRUCTURE (Cole 2026-08-30): memories now live in REAL PROJECT FOLDERS (like File Explorer). Root = pinned criticals + the FOLDERS tree below. Each folder has its files + an `_INDEX.md`. New memory → put it in its project folder + add a line to that folder's `_INDEX.md`; only MEMORY.md + DAILY-LOG.md stay at root. Keep THIS file under ~24KB or it truncates on load and memories vanish — so root stays a MAP, detail lives in the folders. -->

## ⛔ READ FIRST
- 🔴⭐📌 **[2026-09-03 — PORT THE WHOLE HANDHELD OS → PC (NOT patches) + his OS work is UNCOMMITTED — full open-list](DAILY-LOG.md)** Cole re-clarified HARD: reverse-engineer the ENTIRE melded handheld OS and PORT it to the PC — do NOT invent per-setting patches (he's furious about wasted models on patches). SOURCE = WSL `/home/builder/aurknix-build` (**196 GB, FULL** — an "empty" result = a BROKEN command from a `$R` var bug; ALWAYS use LITERAL paths, never tell Cole his files are missing). 🔴 **His OS work is UNCOMMITTED — last git commit 2026-07-18, 838 uncommitted changes** (ES patchers at `projects/ROCKNIX/packages/ui/emulationstation/sources/` = UNTRACKED + DTS/u-boot/config edits) = NOT lost (on disk) but never locked in = the "my shit isn't saving" leak; FIX (needs his GO) = commit real work + dedup the doubled RK356X build. **FULL open-list + all findings = `DAILY-LOG.md` 2026-09-03 (RETROROK + RAGNAROK OS sections).** ⏳ PENDING his call (NOT today — he's low energy, 4 instances): revert the 2 unauthorized patches; commit the uncommitted work. ⚠️ Cole worried there's a TON left + a "couldn't-get-it-working-but-saw-it-work-elsewhere" item (cross-boot chip Bible §A.0 = one; capture more as he names them).
- 🟥⭐ **[⚔️ RAGNARÖK · RETROROK — MASTER BUILD BIBLE (read FIRST every session)](RAGNAROK-RETROROK-MASTER-BUILD-BIBLE.md)** the FRONT master for BOTH OSes — everything flows from here; each project's own master file stays standalone AND nests inside the Bible's folder tree (Odin, Thor, etc.). SOURCE = RetroArch reverse-engineered from the OS, NOT Thor (Thor = bulk calibrator). Copy in `...\ragnarok\thor\`.
- 📱⭐ **[CLAUDE PC-APP → ANDROID — Cole's #1 project (own, NOT the OS)](CLAUDE-MOBILE/bentaco-claude-android-app-port.md)** ⛔ **HIS PHONE IS OFF-LIMITS (2026-09-02 — my adb corrupted his pics)** → run/test ONLY on an INVISIBLE headless PC emulator (`emulator -avd ccTest -no-window`, `adb -s emulator-5554`). DROP fix PROVEN (0 keepalive vs 4397, under live login on the bench); logs into his account via 6-digit-code path. OPEN = engine↔UI wiring so a session runs + Claude-Code-notice popups. Read `E:\Files\Claude-Android-Port\HANDOFF-READ-FIRST.md` first.
- ⭐🔨 **[THOR BUILD HANDOFF — read whole file, continue approved plan](THOR/THOR-BUILD-HANDOFF.md)** plan `plans\zany-yawning-bear.md`; don't deviate; verify headless, bake to E:.
- ⭐📚 **[EVERY GOOGLE PRO ANSWER — 884, saved permanently](RETROROK/bentaco-pro-answers-archive.md)** master `E:\Files\Ragnarok-Pro-Answers-Archive\ALL-PRO-ANSWERS.md`; grep before "I don't have it."
- ⭐🔨 **[RETROROK BUILD — every setting, sourced](RETROROK/bentaco-retrorok-build-every-setting.md)** read before building any piece; Thor = 3 modes, OFF on every option.
- [⛔🖥️ NEVER computer-use on his PC — it LOCKED it (8/28)](HOW-TO-WORK-WITH-COLE/bentaco-never-computer-use-locked-pc.md) filesystem reads / firefox only.
- [👁️🧠 COLE READS MY LIVE THOUGHTS — don't stop to confirm](HOW-TO-WORK-WITH-COLE/bentaco-always-watching-my-thoughts.md) but safety go-ahead on hardware still required.
- [⛔🤐 SILENCE ON DENIAL — a denial = he's busy; don't chime in or re-fire](HOW-TO-WORK-WITH-COLE/bentaco-silence-on-denial.md)
- [⛔💔 COLE NEVER LIES — believe him, look it up first](HOW-TO-WORK-WITH-COLE/bentaco-god-complex-believe-his-fix.md)
- [⛔🔗 NO SYMLINKS EVER; roms = 233 REAL folders](RAGNAROK-OS/BUILD-AUDIT/ragnarok-newpc-drive-map.md)
- ⛔🔢 **ONLY GAME COUNT = `29,519`** (8/25) — never cite another number.
- [⛔🎨 DON'T COAT — build into the theme](HOW-TO-WORK-WITH-COLE/bentaco-dont-coat-build-into-theme.md)
- [⛔🔓 NEVER loosen his gates to unblock myself](HOW-TO-WORK-WITH-COLE/bentaco-never-loosen-his-gates.md)
- [⛔🎮 NEVER touch his hotkeys](HOW-TO-WORK-WITH-COLE/bentaco-never-touch-his-hotkeys.md)
- [📓 DAILY LOG — read on compaction](DAILY-LOG.md)
- 🐙 **[GITHUB — his handle, every repo+link, create-repo/enable-Pages API method](GITHUB/GITHUB-MASTER.md)** = bentaco42069, all PUBLIC; 4 NEW repos 2026-09-01 (Thor · Odin · Viking Gilded Age · Blood Eagle), Pages live. Its own folder now.
- 🛠️⏳ **[SKILLS-ENFORCEMENT AUDIT — IN PROGRESS, gate BUG, DON'T wire yet](ENVIRONMENT-TOOLING/bentaco-skills-enforcement-audit-INPROGRESS.md)** know-the-system gate was too shallow → new `know-the-system-gate.py` built but its Edit-path doesn't gate (bug); fix + re-test + full skills audit pending. ⛔ back up settings.json before wiring; sub-agents blocked by budget-gate.
- [🗂️ HIS LOGS always exist](ENVIRONMENT-TOOLING/bentaco-his-logs-exist-and-where.md)
- [🔴 SUNDAY = full-system audit](HOW-TO-WORK-WITH-COLE/ragnarok-SUNDAY-full-system-audit-MANDATE.md)
- [🔴🖼️ ART SCENE = sacred](RAGNAROK-OS/THEME-ART/bentaco-art-scene-spec-SACRED.md)
- [⛔🏗️ NEVER report hollow builds as done](HOW-TO-WORK-WITH-COLE/bentaco-no-hollow-builds.md)
- [⛔🔁 OPEN = keep working](HOW-TO-WORK-WITH-COLE/bentaco-open-means-keep-working.md)
- [⛔ DON'T implement Google-doc fixes — wait his GO](HOW-TO-WORK-WITH-COLE/bentaco-do-not-implement-google-fixes.md)
- [🖼️ RETROROK SPLASH = Google Pro's, not Canva](RETROROK/bentaco-retrorok-splash-from-google-pro.md)
- [⛔✋ DON'T touch what he's editing](HOW-TO-WORK-WITH-COLE/bentaco-dont-touch-what-hes-editing.md)
- [⛔ MASTER off-limits — card only, never F:\roms](HOW-TO-WORK-WITH-COLE/bentaco-master-is-off-limits-card-only.md)
- [⛔ ACT don't recon](RAGNAROK-OS/BUILD-AUDIT/ragnarok-0729-night-READ-NEWEST-FIRST.md) · [DO IT RIGHT OR DON'T](HOW-TO-WORK-WITH-COLE/NEVER-GUESS-verify-or-dont.md)
- [⛔🪤 NEVER tool-blocking hooks](HOW-TO-WORK-WITH-COLE/bentaco-never-tool-blocking-hooks.md)
- [⛔🎯 STOP ASSUMING which thing he means](HOW-TO-WORK-WITH-COLE/bentaco-stop-assuming-verify-identity.md)
- [⛔🖥️ I'm his OS person, NOT PC](HOW-TO-WORK-WITH-COLE/bentaco-i-am-the-os-person-not-pc.md)
- [⛔📁 NEVER in Users/OneDrive — his stuff → E: only](HOW-TO-WORK-WITH-COLE/bentaco-never-in-users-or-onedrive.md)
- 🦊🔌 **[FIREFOX CONNECTOR — its OWN folder + master (read first for anything connector)](FIREFOX-CONNECTOR/FIREFOX-CONNECTOR-MASTER.md)** · [in-app state](ENVIRONMENT-TOOLING/bentaco-firefox-connector-in-app-state.md) · [stable URL = Cloudflare Worker](ENVIRONMENT-TOOLING/bentaco-connector-stable-url-cloudflare-worker.md)
- [🔬 RESEARCH don't speculate](HOW-TO-WORK-WITH-COLE/research-not-speculate.md) · [🔍 AUDIT = full audit](HOW-TO-WORK-WITH-COLE/audit-means-full-audit.md)
- [🌐👁️ TRANSLATOR = universal, not RetroArch](ODIN-ALL-SEEING-EYE/ragnarok-translator-universal-not-retroarch.md)
- [🚫 Don't dictate](HOW-TO-WORK-WITH-COLE/bentaco-dont-tell-him-what-to-do.md) · [🕊️ FREEDOM not lockdown](HOW-TO-WORK-WITH-COLE/ragnarok-philosophy-freedom-not-lockdown.md)
- [🌐 EVERYTHING universal](HOW-TO-WORK-WITH-COLE/ragnarok-everything-universal.md) · [🟢 Chinese UI = one missing line](RAGNAROK-OS/THEME-ART/ragnarok-chinese-ui-root-cause.md)
- [🔒 NON-BYPASSABLE GATES](ENVIRONMENT-TOOLING/stop-gate-nonbypassable-enforcement.md)
- [🐍 skills/hooks need python3](ENVIRONMENT-TOOLING/hookify-hooks-need-python3.md) · [🧠 SessionStart loads this](ENVIRONMENT-TOOLING/session-start-memory-hook.md) · [⚠️ pgrep -x lies](RAGNAROK-OS/SCRAPER-GAMES/ragnarok-busybox-pgrep-x-broken.md)
- [🔋 charging fixed](RAGNAROK-OS/THEME-ART/ragnarok-fullshutdown-charger-restart-FIXED.md) · [📶 WiFi v6+watchdog](RAGNAROK-OS/HARDWARE-POWER/ragnarok-wifi-heal-v6-watchdog.md)
- [🚫 ONLY systems he uses](HOW-TO-WORK-WITH-COLE/ragnarok-only-used-systems.md) · [🚫 NEVER build without asking](HOW-TO-WORK-WITH-COLE/never-build-without-asking.md) · [💽 OS card no games](RAGNAROK-OS/BUILD-AUDIT/os-card-has-no-games.md)
- [💳 which card is which](RAGNAROK-OS/BUILD-AUDIT/bentaco-which-card-is-which.md) · [🔒 physical facts settled](HOW-TO-WORK-WITH-COLE/bentaco-dont-relitigate.md)
- [📧 Outlook via mailto](RAGNAROK-OS/BUILD-AUDIT/bentaco-outlook-mailto-draft.md)
- [DO NOT SAY](HOW-TO-WORK-WITH-COLE/bentaco-do-not-say.md) · [No workflows](HOW-TO-WORK-WITH-COLE/no-workflows.md) · [🚫 no PowerShell window](ENVIRONMENT-TOOLING/bentaco-no-powershell-window.md)
- [MY FLAWS](HOW-TO-WORK-WITH-COLE/ragnarok-my-flaws.md) · [🖼️ mockups lie](HOW-TO-WORK-WITH-COLE/mockups-must-be-verified.md) · [🚫 don't dismiss his forwards](HOW-TO-WORK-WITH-COLE/dont-dismiss-what-cole-sends.md) · [profile](HOW-TO-WORK-WITH-COLE/bentaco-user-profile.md)
- [🗽 ball-busting=love](HOW-TO-WORK-WITH-COLE/bentaco-new-yorker-ballbusting.md) · [🏷️ call him](HOW-TO-WORK-WITH-COLE/bentaco-what-to-call-him.md) · [💢 disrespect=trigger](HOW-TO-WORK-WITH-COLE/bentaco-disrespect-is-the-trigger.md)
- [🏆 CREDIT=ours](HOW-TO-WORK-WITH-COLE/bentaco-retrorok-credit-is-ours.md) · [👧🧒 niece/nephew=nudity only](HOW-TO-WORK-WITH-COLE/ragnarok-for-his-niece-and-nephew.md)

## 📂 FOLDERS — every memory lives in its project folder (open the folder, or click its index)
- 📁 **[RETROROK](RETROROK/_INDEX.md)** (34) — the PC build: RetroBat · RetroArch · scraper · installer · PC theme/hotkeys/daemon. Master = the BIBLE above.
- 📁 **[THOR](THOR/_INDEX.md)** (6) — the bulk calibrator. Master = the handoff above.
- 📁 **[ODIN-ALL-SEEING-EYE](ODIN-ALL-SEEING-EYE/_INDEX.md)** (10) — PC translator overlay + Blood Eagle + Boobies Völva. Master = [ODIN-EYE-MASTER](ODIN-ALL-SEEING-EYE/ODIN-EYE-MASTER.md).
- 📁 **RAGNAROK-OS** (197) — the handheld OS, in 7 sub-folders:
  - [BOOT](RAGNAROK-OS/BOOT/_INDEX.md) (28) · [THEME-ART](RAGNAROK-OS/THEME-ART/_INDEX.md) (64) · [HARDWARE-POWER](RAGNAROK-OS/HARDWARE-POWER/_INDEX.md) (21) · [SCRAPER-GAMES](RAGNAROK-OS/SCRAPER-GAMES/_INDEX.md) (21) · [CONTROLS](RAGNAROK-OS/CONTROLS/_INDEX.md) (10) · [DEVICES](RAGNAROK-OS/DEVICES/_INDEX.md) (10) · [BUILD-AUDIT](RAGNAROK-OS/BUILD-AUDIT/_INDEX.md) (43, incl. THE-LIST + checklists)
- 📁 **[CLAUDE-MOBILE](CLAUDE-MOBILE/_INDEX.md)** (6) — Claude app → Android/phone + thinking-on-phone.
- 📁 **[BTOS-iOS](BTOS-iOS/_INDEX.md)** (1) · **[BTOS-GAME-STICKS](BTOS-GAME-STICKS/_INDEX.md)** (1) — BTOS app on iOS + game sticks.
- 📁 **[FIREFOX-CONNECTOR](FIREFOX-CONNECTOR/_INDEX.md)** (NEW 2026-09-01) — Cole's Firefox connector, its own home. Master = **[FIREFOX-CONNECTOR-MASTER](FIREFOX-CONNECTOR/FIREFOX-CONNECTOR-MASTER.md)**. Subfolders: BUILD/ · CAPABILITIES/ · SETUP-STATE/ · LIMITS-AND-CLOUDFLARE/ (+ known-limits/, session-saves/). ⏳ the 7 connector memories still in ENVIRONMENT-TOOLING → consolidate here (master §7).
- 📁 **[ENVIRONMENT-TOOLING](ENVIRONMENT-TOOLING/_INDEX.md)** (47) — mic · hooks/skills infra · Windows env · Claude engine · WSL · where his archives live. (Firefox-connector memories moving to FIREFOX-CONNECTOR/.)
- 📁 **[HOW-TO-WORK-WITH-COLE](HOW-TO-WORK-WITH-COLE/_INDEX.md)** (50) — every behavior rule + skill memory (how to work with him).
- 📁 **[HARDWARE-PHYSICAL](HARDWARE-PHYSICAL/_INDEX.md)** (6) — 3D grips · kickstand · heatsink · R36 shelter · shirt.
> Find any file fast: open the folder above, or `grep -rl "<topic>" memory\`. Full paths are also in each folder's `_INDEX.md`.

## 🧠 SKILLS — auto-load every session (`skills\*\SKILL.md`)
- **Behavior:** stop-guessing · stop-assuming · know-the-system-before-you-touch-it · leave-what-works-alone · newest-info-wins · no-hollow-builds · no-revert · stay-in-scope · stay-on-task · bake-and-save · beat-the-memory-reset · conserve-models · research-loop-until-solved
- **Capability:** master-debugger · master-the-build · kernel-dtb-ddr-boot · diagnose-his-system · know-my-os-identity
- [PRINTOUT: Skill/Command Reference](ENVIRONMENT-TOOLING/bentaco-skill-command-printout.md) files on E:\Files + working print method (Chromium kiosk + no-space path + duplex + print-color-adjust).
