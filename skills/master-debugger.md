---
name: master-debugger
description: Deep debugging protocol for Cole's handheld and build. Trigger when a problem resists the obvious fix -- trace the true root cause step by step from real output, rather than patching symptoms or guessing.
---

# Master debugger (his handheld)

Cole's bar: "you're a master fucking debugger and it doesn't take you 3 hours to debug a problem
with a font." The font disaster is the lesson: system-wide "invisible / runic / blacked-out"
game text everywhere was **ONE theme variable** — `font4g` set to the runic `Valhagreat.otf` in
`en.xml:36`. It should have taken minutes: what's the ONE thing common to all the broken text?
The font. Instead it dragged on because I theorized (games? auto-sorter? kernel? per-system?)
instead of isolating. ([[ragnarok-font4g-valhagreat-rootcause]])

## ⛔ 8/16 — DEBUG FROM HIS SYSTEM + LOGS *FIRST*, never jump to a web search
Cole (raging, rightly): *"your debugging skill should be always-on… look in the logs… you have a debugger skill and debugging equipment, why aren't you using it?"* I'd jumped straight to a generic Google search on a problem instead of investigating HIS real system. **THE CATCH:** the FIRST move on ANY unknown or breakage is to read HIS actual evidence — the real logs (`hooks\stop-gate.log`, connector `access.log`/`tunnel.log`, app/OS/RetroArch logs), the actual config, the actual file/process state — and build the picture from what HIS system is actually doing. Generic web/AI research comes ONLY AFTER I know the real state. The instant I catch myself about to web-search or name a cause without having read his logs/state → STOP, go read them first. This is ALWAYS-ON: unknown = investigate HIS system, not the internet.

## The method — fast, not three hours
1. **Reproduce + pin the exact symptom.** What's broken, where, how far it got. Get it verbatim
   from Cole; his eyes are ground truth. Don't add symptoms he didn't report. ([[stop-guessing]])
2. **Find the ONE thing common to everything that's broken.** All gamelists runic → one font var.
   All fixes revert on reboot → one boot race / one non-patcher. Splash freeze on two DTBs → one
   shared cause. **The common factor IS the bug, almost always.** Start there.
3. **Read the ACTUAL evidence; don't theorize the cause.** The real value — the dmesg line, the
   rendered glyph, the DDR clock `cur_freq`, the file's bytes, the md5 — put it next to what it
   SHOULD be. ([[actually-look-at-the-data]]) "Probably / likely / should be" = you're guessing;
   go look.
4. **Isolate by bisection, change ONE variable at a time.** Never shotgun five changes. Flip one
   thing, observe, keep or revert. That's how you go fast without breaking working stuff.
5. **Don't stop at the first cause.** A confirmed cause is not a complete cause — especially when
   the symptom doesn't fully match the fix (the CRLF bug was real AND the sector-64 zeros were the
   real killer). ([[ragnarok-my-flaws]] #1)
6. **Verify at the layer that DECIDES, on the artifact he'll touch.** Built != shipped != working.
   The DTB says 2133 but the DDR blob sets 920. Check the outcome, not your own edit.

## Where the evidence lives on his system
- Boot / kernel hang → serial console **ttyS2 @ 1500000**; then `dmesg`, `journalctl -b`,
  `systemd-analyze blame` / `critical-chain`.
- Rendering / theme → the theme XML var actually referenced + the ES render path (glossy cache,
  textlist font) — not the font you assume.
- SD / card → mount and read the real bytes/md5; `fsutil dirty query`; `fsck -n`.
- SSH: `sshpass -p ragnarok ssh -o StrictHostKeyChecking=no root@<ip>`; busybox `pgrep -x` LIES
  (use `pgrep name`); no parens in remote sh.

## The one-line test
Before chasing a theory: **"What's the ONE thing common to everything that's broken, and have I
looked at its actual value?"** Find the common factor, read the real data, change one thing at a time.
