---
name: ragnarok-retroachievements-ready
description: Achievements are set up and shipping — only his username and password are missing
metadata: 
  node_type: memory
  type: project
  originSessionId: 537df2e9-0e0f-499e-9c9c-ba9a9d3a8c5a
  modified: 2026-07-20T05:49:40.154Z
---

He decided on 2026-07-20 he wants achievements after all. Set up and building.

**One API key was gating two unrelated things:**
- RetroArch unlocks achievements while you play and needs only a username and password.
  That support already shipped — all 14 `cheevos_*` keys are in the RK356X retroarch.cfg.
- EmulationStation's achievement **browser** queries the RetroAchievements web API and
  genuinely needs `CHEEVOS_DEV_LOGIN` supplied as an env var at build time.

The bug: `ApiSystem::isScriptingSupported(RETROACHIVEMENTS)` returned false without that
key, which hid the **settings screen** too — so there was no way to enter a login on the
device and the working in-game half stayed off permanently. Now returns true; the browser
still degrades without a key, which is correct.

**Shipping on:** badges, leaderboards, unlock sound, auto-screenshot, rich presence,
challenge indicators. **Off:** hardcore, unofficial achievements, verbose.

**`cheevos_enable` is deliberately false** — turning it on with no account means a
failed-login message every game launch. He flips it after logging in at
Accounts → Afreksstillingar | Retroachievement Settings.

`cheevos_username` / `cheevos_password` / `cheevos_token` are empty **on purpose** — his
account, never mine to fill, not even placeholders.
