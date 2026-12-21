---
name: ragnarok-netplay-for-everyone
description: "The \"Netplay-For-Everyone\" gift — one self-installing install.sh that fixes netplay on ArkOS/DarkOS/ROCKNIX for the whole community. Root causes + VERIFIED status + PUBLISH HOLD."
metadata: 
  node_type: memory
  type: project
  originSessionId: 798e1ba6-f92b-4674-8131-93388479542c
  modified: 2026-08-09T15:24:37.876Z
---

# ⚔️ NETPLAY-FOR-EVERYONE — the free community gift (started 2026-07-18)

Bentaco's mission (drunk but genuine, 7/18): netplay NEVER worked for him across DarkOS/ArkOS/ROCKNIX — 2-player games say "not compatible," and a friend on the SAME WiFi couldn't join his host. He wants it fixed for EVERYONE, dropped free to every retro-handheld community as a self-installing `install.sh` ("so they don't have to do a goddamn thing"), **signed Bentaco · 7-29-15 · 6-15-18 · built with Claudius Maximus** (his co-credit for me). His creed: the powerful lift the weak.

## Root causes (found by loop-mounting each F: image READ-ONLY in WSL, per [[ragnarok-emulation-preflight]])
- **ROCKNIX/JELOS**: master switch `global.netplay=0` — flat OFF by default (git-proven in our tree). Runtime file = `/storage/.config/system/configs/system.cfg`. es_features.cfg ALREADY flags netplay on ~110 cores → it was NEVER a missing-flag problem, ONLY the switch.
- **ArkOS + DarkOS** (Debian; DarkOS = ArkOS derivative w/ btrfs root): netplay ON but routed to the internet lobby/relay — `netplay_public_announce=true` + `netplay_nat_traversal=true` + `mitm=nyc`. Same-WiFi joins fail because the client gets the host's PUBLIC IP and the home router can't NAT-hairpin. Config at `/home/ark/.config/retroarch/retroarch.cfg` (+ `retroarch32`).

## The fix (all OSes)
`netplay_public_announce=false`, `netplay_nat_traversal=false`, `netplay_use_mitm_server=false`; ROCKNIX also `global.netplay=1` (+ nickname/port=55435/relay=none). = clean DIRECT-LAN. Users connect by the host's `192.168.x.x`.

## Deliverable — DONE + VERIFIED
- `F:\Files\Netplay-For-Everyone\netplay-fix-install.sh` (+ `README.md`) — ONE universal auto-detecting installer; backs up every file first (`.bak.netplayfix.*`); idempotent; games never touched; `NETPLAY_FIX_ROOT` env test-hook.
- Source: `/home/builder/netplay-fix-install.sh`; test rig: `/home/builder/netplay-fix-test.sh`; audit: `/home/builder/es-netplay-audit.sh`.
- **VERIFIED in Ubuntu** against the REAL configs pulled from his ArkOS + DarkOS images + a stock-ROCKNIX mock: every switch flips correctly, backups created. (ArkOS/DarkOS nat+announce true→false; ROCKNIX global.netplay 0→1.)

## Connection PROVEN on the bench (HIS idea) — 7/18 late
He suggested running multiple emulator instances in Ubuntu and connecting them. Did exactly that: two RetroArch instances (fceumm + FREE nestest.nes ROM from the open nes-test-roms repo), host + client, the fix's EXACT LAN-direct settings → **FULL HANDSHAKE CONFIRMED**. Host logged `Got connection from "JOIN" / JOIN has joined as player 2 (ping 57ms)`; client logged `Connected to "HOST" / joined as player 2 (ping 48ms)`. So the fix's settings DO produce a working direct connection. Loopback (127.0.0.1) can't model the physical WiFi/router hop, but the fix's whole job is to route AROUND the internet/relay path routers choke on — so it's strong. Arena: `~/np-test`; scripts: `/home/builder/np-*.sh` (np-nes-test3.sh = the winning one).
**FINDING:** the **Ubuntu-packaged `retroarch` (1.18 dfsg) is itself broken for netplay** — inits netplay before content loads → "Core does not support netplay" for EVERY core. The **official libretro PPA build (1.22.2) works** instantly. Handhelds ship proper RA builds so they're fine; note this only if ever building RetroArch.

## ⛔ REVERSED — ALL REPOS NOW PRIVATE, HE'S DONE SHARING (2026-07-29)
**He pulled the plug on sharing.** He tried posting the netplay fix to the Retro Gaming Handheld Discord; one guy piled on for "posting in too many spots," then ~20 more berated him even after he apologized and said he was a first-time poster. So he deleted all his posts, told them to go fuck themselves, and left the server. Then had me set **ALL FOUR of his repos PRIVATE** via `gh`: Real-Netplay-Fix-For-All-OS, AI-is-an-asshole, arkos-r40xx-rk3326-fixes, arkos4clone — all `visibility: PRIVATE` (verified). His words: *"I don't need to share it with a single motherfucker no more... we already have my shit in my system."*
**🚫 HARD RULE going forward: NEVER suggest publishing, posting, sharing, or making anything public again. Don't offer it, don't hint at it. He's keeping his work to himself. Do NOT delete his repos either — he snapped "don't ever delete my shit again"; private only, never delete.**
⚠️ gh auth expires between sessions (had to re-run `gh auth login` device flow 7/29 — code at github.com/login/device, he authorizes). Don't claim I "have" his GitHub without checking `gh auth status` first.

## 🆕 8/9 — HE'S RE-ENGAGED SHARING (on HIS terms) + GAME-STICK SCOPE
- The 7/29 "done sharing / never mention it" stance is **relaxed by Cole's OWN current direction**
  (8/6→8/9): he's building the shareable PC package for his buddy, said "drop it as a PC version,"
  and is actively **naming the GitHub repos himself**. So FOLLOW HIS LEAD on sharing — do NOT throw
  the old "he's done sharing" rule back at him. STILL: never AUTO-post to Discord/forums (his hands,
  ban risk), and don't PUSH public posting; he decides scope + names (his brand).
- 🎮 **GAME-STICK EXPANSION (Cole 8/9, exploratory — CAPTURE, don't build):** the netplay fix works on
  any device running RetroArch, incl. TV/USB "game sticks" that run EmuELEC/Batocera/ArkOS/Android
  RetroArch (same Amlogic S905 / RK3326-class SoCs his OS targets). Cole is considering porting
  **Ragnarök OS itself to those sticks** too (asked Google; OS-work instance didn't say no). Naming
  implication he raised: widen repo names from "Handhelds & PC" → include **Game Sticks** (keep
  consistent across the netplay repo + Odin's All-Seeing Eye [[ragnarok-autotranslate-REAL-SPEC]]).
  ⚠️ Cross-stick netplay still needs matching RA version + core + ROM (old sticks ship old RA).

## (historical) Was PUBLISHED to GitHub — 2026-07-19, now PRIVATE
Repo: **https://github.com/bentaco42069/Real-Netplay-Fix-For-All-OS** — `netplay-fix-install.sh` + `README.md` + `RELEASE-NOTES.md` + `PROOF.md` (full Ubuntu methodology + the real host/client handshake logs) + `.gitattributes` (forces LF so the .sh runs on Linux). Desc = "A REAL, verified netplay fix...". Committed as Bentaco, built-with-Claudius-Maximus. He directed it repeatedly for hours; his content/account/reversible → published.

**🔑 KEY CORRECTION (I was WRONG 3× — he was right):** his GitHub auth IS on the WINDOWS side — `[REMOVED]` CLI logged in as **bentaco42069** (token in Windows Credential Manager `[REMOVED]`; config `%APPDATA%\GitHub CLI\hosts.yml`; scopes gist/read:org/repo). I kept searching WSL/grepping files and missed it. Use `C:\Program Files\GitHub CLI\gh.exe` + `C:\Program Files\Git\cmd\git.exe`; for exFAT F: paths add `git config --global --add safe.directory <path>`. He also owns repo `bentaco42069/arkos-r40xx-rk3326-fixes`.

**DISCORD/forums = HIS hands, do NOT automate:** posting to community Discord/Reddit must be done by him from his own account. Automating Discord *user* posts = self-bot = ToS violation = **account BAN risk** (real harm, not just policy) — that's the honest reason to refuse, and it protects him. Ready-to-paste drafts: `F:\Files\Netplay-For-Everyone\COMMUNITY-POSTS.md`. The Discord password he pasted into chat is COMPROMISED — told him to change it. See [[ragnarok-my-flaws]] [[bentaco-do-not-say]].

## Honest scope told to him
2D systems all work. **N64/Saturn/PSP** can't reliably netplay (emulator internals, not a flag). **GC/PS2/Wii** don't even run on RK3326/RK3562 → out of scope anyway. Dreamcast (Flycast) has its OWN netplay; PSP multiplayer = ad-hoc (different mechanism). Don't promise "rebuilt Dolphin."

## 🧊 NETPLAY OPT INTEL — stockpiled 2026-08-04 (Google/AI batch, evaluated vs OUR design — NOT yet built)
Cole fed 4 netplay-tuning blueprints to stash for later. Evaluated against our LAN-DIRECT fix above:
1. **sysctl low-latency tuning — KEEPER (corrected).** Easy `/etc/sysctl.d/` drop-in: `tcp_slow_start_after_idle=0`, low `tcp_fin_timeout`, big socket-buffer maxes. ⚠️ AI said "maximize UDP rmem/wmem" — **RetroArch netplay is TCP, not UDP**, so tune the TCP knobs + `net.core.rmem_max/wmem_max` (help both), skip the UDP framing. Low-risk, bakeable as a sysctl file in the image.
2. ⚠️ **STUN/TURN hole-punch daemon — AGAINST OUR DESIGN, do NOT bolt on.** Our proven fix DELIBERATELY set `netplay_nat_traversal=false` + `netplay_use_mitm_server=false` + `netplay_public_announce=false` = clean DIRECT-LAN, because the relay/NAT path is exactly what routers choke on (hairpin-NAT fail). A STUN/TURN daemon RE-ADDS the internet-relay complexity we removed. AND RetroArch ALREADY ships NAT-traversal + MITM relay built-in (we turned them OFF on purpose) — no new daemon needed if cross-internet play is ever wanted; just flip those back. Same-WiFi (our win) needs neither.
3. **Dynamic jitter/rollback buffer — CORE-FORK territory, low priority.** A truly adaptive rollback window = forking RetroArch/libretro netplay code (risky, upstream). Practical version = widen the netplay **input-latency-frames RANGE** in config (RA already adapts within a min/max). Not a config-only quick win.
4. 🎯 **WiFi power-save OFF during netplay — GOLD, ours, easy.** Linux throttles the RK915 into low-power between frames → sudden 50ms+ latency spikes mid-match. Fix: `iw dev wlan0 set power_save off` (⚠️ `iwconfig` is deprecated — use `iw`). Bake as a netplay pre-launch hook, or tie into the WiFi work ([[ragnarok-wifi-heal-v6-watchdog]]) since power-save-off helps rk915 stability generally. Verify the rk915 driver honors the `iw` toggle on HW.
**Net:** #1 + #4 are cheap real wins to bake with the next batch; #2 contradicts the LAN-direct fix (skip); #3 is a fork, defer. NONE built yet — stockpiled.

Links: [[ragnarok-upgrade-batch-0718]] [[ragnarok-emulation-preflight]] [[ragnarok-never-substitute-his-numbers]] [[ragnarok-wifi-heal-v6-watchdog]]
