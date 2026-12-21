---
name: ragnarok-0804-live-deploy-to-54
description: "8/4: Cole's daily card was the OLD image (nothing deployed) = everything ugly/reverted. Did a LIVE /storage deploy to the device at 192.168.68.54 (NEW IP, was .73): patched ES binary + theme gold/font/positions + calendar + bright icons, all bound over /usr, with a boot-restore so it survives reboot. Big reverts fixed live WITHOUT reflash. Sliders+keyboard still need a CLEAN full build."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-05T02:06:06.345Z
---

# 🔧📲 LIVE DEPLOY to device .54 (2026-08-04) — fixed the ugly card without a reflash

## 🆕 2026-08-05 REDEPLOY — new ES binary md5 `7b9f8f3e1ec065ea36411c1b673017da` (ES pid 253314)
Replaced the d8aed1f6 binary via `deploy2.sh` (staged `es-newbuild.new`, BIND OK, ES restarted clean, no game running). The new binary adds, live on .54:
- **ScreenScraper WORKS now** — `bmdhacks`(dev key) went 0→**1** (built with `SCREENSCRAPER_DEV_LOGIN` env). Main-menu Scraper = the internal picker + middle-screen download box (my old background-reroute patcher was UNWIRED).
- **Menu moves** (Update→Game Collection Settings, Moonlight→Network Settings), **tier consent** (valkyries-engage=1), **main-menu Rage removed** (folder Handvirk hook intact).
- **RA username set LIVE**: `[REMOVED]` in `/storage/.config/system/configs/system.cfg` → `[REMOVED]` (enable stays 0; Cole enters password once on-device to turn on).
- Full 0805 image also built + content-verified + copied to `C:\Users\Benta\Downloads\Ragnarok-BT-OS-RG43V-0805-EVERYTHING.img.gz` (sha256 `7ac32a9c…6887b47`). [[ragnarok-0804-vpro-source-bakes]]
- ⚠️ GOTCHA that bit me: `ssh host 'cmd'` inside a script piped via `bash -s < file` **eats the rest of the script as ssh's stdin** → later steps silently never run (my deploy2.sh step got swallowed; only the scp ran). FIX: one single `ssh 'bash -s' <<'REMOTE'` session (all steps remote), or add `ssh -n`. [[wsl-no-approval-prompts]]
- STILL not done: Tools/Last-Played tile ICON move-up (needs Cole's art call — recomposite ghosts, no clean layer).



## The situation
Cole's daily-driver card (in the V Pro) was the **OLD image** — assessment showed stock ES (Jul 28), **NO /storage overrides, NO patched ES, NO date-fill, NO theme binds**. That's why EVERYTHING looked reverted/ugly. Games safe (separate card, mounted at /storage/roms). **Device IP is now `192.168.68.54`** (was .73 — new card grabbed a new DHCP lease). SSH root@192.168.68.54 / ragnarok. Hostname=Ragnarok, essway=ES service.

## What I deployed LIVE (all reversible bind-mounts, games untouched)
1. **Patched ES binary** = the 8/2 `es-newbuild` (md5 **f7d010ec**) → `/storage/es-newbuild`, bound over `/usr/bin/emulationstation` via `deploy2.sh`. Fixes: folder-art (O/Ragnarök), black/invisible text, descriptions.
2. **Theme XMLs** from CURRENT build source → `/storage/ragnarok-{theme,horizontal_details,artflix,alekfull,en}.xml`, bound over the device theme. Fixes: gold FFE066, font4g=NorseBold (kills runic gibberish), sysname positions 0.695, selector.
3. **Calendar** `050-ragnarok-date-fill` + **bright icons** (`ragnarok-icons`) + `rag-persist-binds.sh`.
4. **Boot-restore**: `/storage/.config/autostart/010-ragnarok-restore` re-applies ALL binds + calendar at every boot (idempotent) → survives reboot. 19 theme binds + ES-bind confirmed active.

## ✅ COMPLETE — all reverts now fixed live (final)
After a CLEAN ES build (`./scripts/clean emulationstation` + build, as builder — script `/home/builder/rag-clean-build.sh`, log `rag-clean-build.log`), the complete binary **md5 d8aed1f6** was deployed via deploy2.sh (ES pid 84903). It has ALL patches (verified in build-dir SOURCE: DetailedContainer folder-art=1, ISimpleGameListView=2, ButtonComponent keyboard=1, GuiTextEditPopupKeyboard see-through=2, GuiMenu battery-in-sliders=1; log shows every patcher `DONE`). So on the device now: folders + black-text + descriptions + **dup-sliders** + **keyboard-selector** + gold/font/positions/calendar/icons — EVERYTHING. Boot-restore binds /storage/es-newbuild (=the complete binary) at boot.

## ⚠️⚠️ KEY LESSON (I got this WRONG first): COMMENTS DON'T COMPILE INTO THE BINARY
I initially "verified" the binary with `strings BIN | grep "folder with its OWN picture"` etc. — those are CODE COMMENTS, which the compiler strips, so they read 0 EVEN WHEN THE PATCH IS APPLIED. I wrongly concluded the fresh binary "lost folder-art" and deployed the older 8/2 one instead. WRONG. **To verify a fix is in a binary: check the build-dir SOURCE `.cpp` for the patch (grep the source, not the binary), or grep the binary for a STRING LITERAL the patch adds (UI text like "Battery Size"), NEVER a comment.** The clean build d8aed1f6 was complete all along. (`rag-inc-build.sh` incremental was also fine — my check was the bug, not the build.) [[NEVER-GUESS-verify-or-dont]] [[actually-look-at-the-data]]
