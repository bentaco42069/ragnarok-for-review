---
name: ragnarok-game-downloaders
description: "The TWO in-OS game-download features + their 8/6 state. (1) Archive Downloader (archive.org button) = REWRITTEN + baked (size-cap kills the GB romset monsters, relevance sort, type-to-filter big sets, collection drill, readable dialogs) — needs on-device UI test. (2) RGE box = Batocera Content Downloader (GuiBatoceraStore) — compiled into ES but HIDDEN because /usr/bin/batocera-store helper is missing; build it to activate. Both are in packages/misc/modules."
metadata:
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-13T20:43:13.827Z
---

# 🎮 The in-OS game downloaders. Baked in `packages/misc/modules/sources/`.

## 🕊️ DECISION (Cole 8/13): ALL THREE download paths at once — for FULL AUTONOMY, not pick one
Cole wants EVERY way to get games available simultaneously — his freedom-not-lockdown philosophy ([[ragnarok-philosophy-freedom-not-lockdown]]; "absolute autonomy of the player"). The download suite = **(1) Archive Downloader** (live archive.org search) + **(2) RGE Box** (curated store) + **(3) a WEB BROWSER** (download from anywhere — the new internet/browser OS feature, [[ragnarok-multidevice-plan]]). The enabler for ALL of it = working internet + HTTPS on the device, which is **DONE** (WiFi + the cert symlink fix [[ragnarok-curl-cacert-rocknix-mismatch]]).
⛔ **REJECT the AI-paste "homebrew fetcher" scripts** — they hardcode FAKE archive IDs (`gba-homebrew-collection-legal`, `nes-public-domain-library`, `sega-genesis-indie-free-play` — NONE exist) = a fake-ass downloader that pulls nothing. The REAL Archive Downloader does a LIVE `advancedsearch.php` API query against archive.org. **Do NOT invent a new one — finish the REAL ones.** (archive.org access = legal per Cole, he's done it, others do it — do NOT relitigate it with him.)
**OPEN work (all OS-side, gated on the handheld + his GO):** Archive Downloader on-device UI (tiny dialog + real test) · RGE Box `/usr/bin/batocera-store` helper build · the browser (internet feature).

# 🎮 The two in-OS game downloaders (8/6). Both baked in `packages/misc/modules/sources/`.

## ① Archive Downloader (the archive.org button) — ✅ REWRITTEN + BAKED 8/6
`Niðurhal Skjalasafns (Archive Downloader).sh` (in misc/modules/sources = baked, survives flash; backup `*.bak-preclean-20260806`). Cole: the old one "was useless" — search dumped whole TOSEC/romset collections (3109 files), many picks → "no recognized files"→blink, tiny dialog.
**Fixes (verified against live archive.org API):**
- **Size cap** `item_size:[0 TO 4000000000]` — excludes the multi-GB romset MONSTERS (there's a 326GB "Best Set", a 37GB No-Intro). Keeps individual games + reasonable per-console sets (100-700MB).
- **RELEVANCE sort (default), NOT downloads** — downloads-sort floated useless generic meta-items (`ni-romsets` = just torrents/xml, 0 real ROMs = the "no recognized files" trap) and unrelated popular MS-DOS. Relevance ranks the specific set you searched ABOVE those. Verified: "sega game gear romset" → real 152MB GG romset #1.
- **Item SIZE shown** in results (`[152MB] title`) so you can tell one-game vs a set.
- **Type-to-filter** a big set's file list (>40 files → "type part of a game name") = kills the 3000-file wall.
- **Collection drill**: if picked item is `mediatype:collection` with no direct files → query `collection:<id>` for member items.
- Bigger dialogs + tries `setfont` for the tiny-text complaint.
⏳ **Needs on-device UI test** (the curl/API logic is verified here; the dialog flow + font need the real handheld). API endpoint `https://archive.org/advancedsearch.php` (q, fl[], sort[], rows, output=json) + `/metadata/<id>` (files) + `/download/<id>/<file>`. No creds. [[ragnarok-curl-cacert-rocknix-mismatch]] made https work on-device.

## ② RGE box = Batocera Content Downloader (GuiBatoceraStore) — ⏳ IN SOURCE BUT NOT ACTIVATED (Cole: I missed this)
**📍 WHAT "RGBOX / RGE Box" ACTUALLY IS — RESOLVED 8/13 via AISLPC's OWN docs (his photo + manufacturer source, NOT a guess):** On AISLPC devices (his RG43V Pro's STOCK firmware), hold POWER → popup = **Shutdown · Restart · "RGBOX AND EE"** (photo confirmed). **"RGBOX AND EE" = a DUAL-SYSTEM SWITCHER** between two environments: **RGBOX** (AISLPC's stock frontend, which INCLUDES a built-in game-download "Download" tab) and **EE = EmuELEC**. So it's BOTH — a switcher (into RGBOX) AND RGBOX carries the downloader. ⚠️⚠️ **CORRECTION — this is NOT our `GuiBatoceraStore`**; my earlier note conflated them. RGBOX is AISLPC's **PROPRIETARY stock environment** → can't "port the binary" (the AI-paste extract-the-app / manifest.json steps are FANTASY). AISLPC's own disclaimer: the built-in downloader is **third-party**, they don't host/control content. **FOR RAGNARÖK we do NOT port RGBOX** — our OWN equivalent of its downloader = the **Archive Downloader** (Odin's Blessings, live archive.org search) + optionally activating our Batocera store (§② below) + the browser; same capability, and it's OURS [[bentaco-retrorok-credit-is-ours]]. Source: aislpc.com/blogs/handheld-console-guide/how-to-download-games. (The §② `GuiBatoceraStore` notes below are still a REAL separate thing in our ES — just NOT what "RGBOX" is.)
The "hold-a-button box that shows game sections" = the compiled ES feature **`GuiBatoceraStore`** (es-app/src/guis/GuiBatoceraStore.cpp — PRESENT in our ES). GuiMenu.cpp:1924 adds the "Efnissækir / Content Downloader" entry **only `if (isScriptingSupported(BATOCERASTORE))`**, which (ApiSystem.cpp:1990) just checks whether the executable **`batocera-store`** exists in PATH. **Our build has NO batocera-store → the box is compiled in but permanently hidden.** THAT is "in the source code but not activated."
**TO ACTIVATE:** ship a `/usr/bin/batocera-store` helper (a package that installs it) implementing the verbs ES calls: `list`, `install "X"`, `remove "X"`, `refresh`, `update`, `clean-all` (+ optionally `batocera-es-swissknife --emukill`).
- **`batocera-store list` output format = XML** (ApiSystem.cpp:2226 `getBatoceraStorePackages` parses via pugixml): `<packages><package><name>…</name><repository>…</repository><available_version>…</available_version><description>…</description><group>…</group>…</package>…</packages>`.
- Content source: Batocera's own store (`updates.batocera.org`, 200) is mostly themes/bezels/ports — Cole wants it to serve **GAMES**. So the real win = a helper whose `list` serves game packages (could bridge to archive.org). Point install at real downloadable game content.
⏳ Needs building + on-device test (the box appearing is the first proof).

### 8/6 Google plan for the batocera-store helper = GOOD architecture (mock-store bridge)
Design: `/usr/bin/batocera-store` (chmod +x) bridges ES to a simple JSON manifest (games.json on GitHub/archive) → emits the XML on `list`. Verbs: list/install/remove/update/refresh/clean-all. Install downloads to `/storage/roms/<system>/` (games) or `/ports/`; state tracked in a text DB; installed_version present+match=INSTALLED, lower=UPDATE, missing=AVAILABLE. Content = homebrew/public-domain/preservation (itch.io/GitHub releases/archive.org) — legal.
⚠️ VERIFY vs the REAL source Sunday before building: (1) FULL `<package>` schema — the `getBatoceraStorePackages` parse loop had MORE fields after `<group>` (Google may have missed required ones like status/arch/size/url); read the whole loop. (2) install PROGRESS format — Google claims ES parses `Downloading: XX%` on stdout; that's a GUESS, confirm in the real install callback. (3) rescan mechanism (touch gamelist.xml / killall -HUP / auto). Then build the mock helper + on-device test.
- 🔑 **LINE-BUFFERING (real, keep it):** the helper MUST force line-buffered stdout (`stdbuf -oL` / explicit flush) or the ES progress bar sits at 0% then jumps to 100% (shell buffers the pipe).
- ⚠️ **Progress token = [REMOVED], don't guess:** Google says ES parses `>>> N` (or `PROGRESS: N%`). `>>> N` IS a real Batocera convention BUT Google hedged ("typically/looks like"). READ the real parser in `ApiSystem.cpp` (executeScript/enumeration callback, local build tree) → emit the EXACT prefix or the bar stays dead.
- ⚠️ **Post-install refresh = VERIFY, don't blindly SIGHUP:** Google flip-flopped on `killall -HUP emulationstation` (earlier warned it'd "kill the store UI too abruptly"). SIGHUP may not mean "reload gamelist" in this fork. Check what GuiBatoceraStore actually does after install; `touch /storage/roms/<sys>/gamelist.xml` is the low-risk fallback. Themes/bezels auto-refresh via refreshAll(); games/ports need an explicit trigger.
- 📖 Batocera wiki (content_downloader): the store DOES offer "freely distributed games" + themes + bezels (Bezel Project) + cheats, via the Pacman package manager; packages "need to be written for Batocera." Confirms games ARE in scope but require packaged content → the mock-store JSON-manifest bridge is the right path for Cole's game repo.

See [[ragnarok-game-transfer-and-store]] (Samba drop + auto-sorter), [[ragnarok-romfolder-button]].
