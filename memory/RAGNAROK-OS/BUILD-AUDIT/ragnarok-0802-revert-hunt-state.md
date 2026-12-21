---
name: ragnarok-0802-revert-hunt-state
description: "8/2 marathon: WHY his fixes revert on reboot + what's fixed. ROOT CAUSE = fixes baked into the ES PROGRAM lose the boot race (ES loads stock before /storage/es-newbuild bind swaps in); file-based fixes (pop-ups) persist fine. Cole's mandate: BAKE everything to source -> ONE clean flash (with DTB work). Make things show on-device interim."
metadata: 
  node_type: memory
  type: project
  originSessionId: 905181ea-8378-4d11-be68-deb8281f2b95
  modified: 2026-08-02T12:30:23.127Z
---

# 8/2 REVERT HUNT — root cause, what's fixed, what's left (READ before touching any of this)

## THE root cause of "everything reverts on reboot"
The custom EmulationStation PROGRAM (`/storage/es-newbuild`, the patched binary) is bind-mounted over `/usr/bin/emulationstation` on boot by `/storage/.config/autostart/es-binpatch-mount.sh`. **On boot ES loads BEFORE the bind reliably swaps it in, so ES runs the STOCK program** and every compiled-in fix vanishes at once (the shine/no-blackout, Reiði slider window, black-bar, menu art). Cole's exact words: the recent fixes "never even attached originally." File-based fixes (the pop-up PNGs, theme XML ES re-reads) DO persist — Cole confirmed **"pop ups held."** So: file/theme fixes survive; PROGRAM fixes don't, on-device. The clean answer is Cole's: **bake into a real image + one flash** (a baked squashfs loads everything fresh — no race, no bind).

## COLE'S MANDATE (8/2, locked): BAKE EVERYTHING to source → ONE clean flash when the WHOLE list is done (there's DTB work too). His stance was ALWAYS "get it 100% right, flash ONCE" — NOT anti-flash, anti-flashing-5-times-half-baked. Also: make fixes visually show on the handheld in the interim where possible.

## ✅ DONE + verified this session (on-device, persist)
- **WiFi 4-reboots FIXED + PROVEN.** `/storage/.config/ragnarok-wifi-connect-heal.sh` = v4 (interface-agnostic, escalating: gentle→driver reload→SDIO host re-probe). Root cause of the 4-reboots: RK915 SDIO probe race (card not ready when dwmmc probes; bus drops 400→100kHz; rk915 load at ~14.6s triggers the rescan that enumerates it at ~15.4s — on bad boots the rescan misses). Old heal churned because it hunted hardcoded `wlan0` while reloads climb the iface (wlan0→wlan10). **TESTED: killed rk915, heal recovered WiFi in ~16s (one reload), no reboot.** Enabled on boot (ragnarok-wifi-connect-heal.service, After=connman).
- **A. ES-program mount bulletproofed:** `es-binpatch-mount.sh` rewritten to verify (renderGlossyTextCache+Handvirk markers), re-bind + retry (5x), log to /var/log/ragnarok-fixup.log. (Doesn't fully beat the boot race — see root cause; the real fix is the flash.)
- **B. Colors locked:** `options/backgrounds/artflix.xml` (+alekfull) had NO /storage copy/bind — rode 100% on base image. Staged to /storage/ragnarok-artflix.xml + `theme-bg-mount.sh` (boot bind). clockcolor=FFCE3A colours clock/date/battery/divider (one var).
- **Pop-ups/outlines:** were in the KODI-ONLY `/storage/.config/autostart.sh` (runs only under kodi-autostart.service, never on normal boot). Moved to `/storage/.config/autostart/theme-console-mount.sh` + `theme-systems-mount.sh` (the DIRECTORY runs every boot via /usr/bin/autostart — CONFIRMED in /var/log/boot.log). **Cole confirmed they held across a reboot.**

## VERIFIED FACTS
- The current `/storage/es-newbuild` (Aug 1 04:14, md5 `287dc7f1dbfbcd490f2c0b56cc85e3e6`) IS the patched build: has the **no-darken glossy fix** (`bot=base` in Font.cpp renderGlossyTextCache, source `apply-glossy-text.py`), `Handvirk` slider intercept, `openPerformanceManager`. So the shine/no-blackout/Reiði-window ARE in the program — they just lose the boot race.
- The description "gradient" = the ES gloss (`renderGlossyTextCache`), NOT a theme colorEnd (there is ZERO colorEnd in any theme file). "Solid dark gold" description = stock program (no gloss). The **subtle** 7/29 gloss (top +22%, no bottom-darken) is what Cole APPROVED (kills the "blacked-out" text); dramatic two-tone caused blackouts.
- **Black bar (E)** on the Tools "Install ROM Directories and BIOS" row: name is plain Latin (not a font/tofu issue); no selectorImage in theme (selectorColor transparent). It's the SELECTED row in darkness-3 gold `9C6B10` blacked-out by the gloss WHEN the stock (darkening) program is running (boot race). Cole: the DARKER selection is what he chose (good); the "blacked out completely/invisible" is the revert. Should resolve when the no-darken program is reliably loaded (flash).

## 🔧 LEFT TO BAKE (source locations found)
- **G (remove main-menu "Til Baka / BACK") + H (add outline/glow to the version footer):** BOTH live in `GuiSettings::ragApplyBottom` — the footer builder = **two rows**: backRow "Til Baka / BACK", verRow "Ragnarök/RAGNAROK (V.072915061518) (Ragnarök / RAGNAROK)", gold FFCE3AFF, Valhagreat+NorseBold, NO glow. Chain: impl in **`0102-ragnarok-rage-window.patch`** (`ragSetBottomText`), decl by `ragnarok-window-glue.py`, copied to `ragApplyBottom` by `ragnarok-fix-everything.py` (§4b), GuiMenu routed to it by `ragnarok-version-canon.py`. G = drop backRow from the vgrid (make 1-row). H = `setGlowColor(0x000000FF)+setGlowSize()` on the verRow segments (verify TextComponent glow API first). Bake via a NEW post-patcher (safer than editing the .patch — see [[ragnarok-es-patch-crlf]]) that edits GuiSettings.cpp ragApplyBottom AFTER fix-everything runs; wire LAST in emulationstation package.mk. The Tools footer he loves = baked PNG `art/rag-footer-strip.png` (render_footer_strip.py) — H should MATCH that look.
- **D (Odin folder shows Tools art):** the visible bg = per-SYSTEM `theme/11/horizontal_details.xml` rag_bg `./assets/backgrounds/Artflix/${system.theme}.jpg` → for Tools = `Artflix/tools.jpg` (== shield-maiden, md5 83448e33). No per-folder mechanism; painted behind everything in Tools incl. inside Óðins Blessanir. Old fix only changed the gamelist folder `<image>` (never the visible surface). Needs a theme/engine change to show the folder's own image as the bg.
- **C (Ragnarǫks Reiði slider window):** binary has openPerformanceManager + the `getPath().find("Handvirk")` launch-intercept. Documented crash history (malloc_consolidate). Verify it opens (doesn't dump to menu) once the no-darken program is reliably loaded.
- **F (boot lag 17.4s):** main tunable = `ragnarok-perf-persist.service` `ExecStartPre=sleep 8` (parallel, gates ragnarok.target+perf apply, not ES appearance). Rest is stock (kernel 4.4s, sway-init 2s). Trim via a /storage/.config/system.d drop-in, carefully (perf race).

## ⚠️ Tools menu also has its OWN reverter: `/usr/lib/autostart/common/001-sync-modules` (`rsync -a --delete /usr/config/modules/ /storage/.config/modules/`) wipes the Tools folder to the base image EVERY boot; `099-tools-fixup.sh`→`/storage/.config/ragnarok/tools-fixup.py` re-applies gamelist deltas (self-heals the DATA layer: names, RAGE modes, folder image tags).

## GOTCHAS
- **uinput navigation is UNRELIABLE** over SSH: `/storage/uinput_key.py` keycodes — 28=opens MAIN MENU, 30=SEARCH; neither enters a system cleanly. Use Cole's eyes at the device for on-device verification, or find the real confirm keycode.
- grim needs the COMPOSITOR (sway) env, not the ES client: `CP=$(pgrep -f sway|head -1)`, use its XDG_RUNTIME_DIR (/var/run/0-runtime-dir) + WAYLAND_DISPLAY.
- Device SSH: `sshpass -p ragnarok ssh -o StrictHostKeyChecking=no root@192.168.68.73` (now on wlan0 after a clean reboot).
- Don't push the PC build tree wholesale to the handheld (Cole: old/janky) — but reading it + baking to source + rebuilding IS the plan.

Links: [[ragnarok-glossy-text-blackout-rootcause]] [[ragnarok-statusbar-calendar-SOLVED]] [[ragnarok-wifi-connect-heal]] [[ragnarok-es-clean-build-debt]] [[ragnarok-version-footer]] [[ragnarok-sliders-norse-and-permanence]] [[ragnarok-es-patch-crlf]]
