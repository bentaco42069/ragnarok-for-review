---
name: bentaco-dont-build-what-already-exists
description: "Cole's #1 recurring rage this whole week: he tells me a thing ALREADY EXISTS (a file/build/feature/answer), and instead of SEARCHING his files and using/extending it, I go build something new/wrong. Applies to ANY build, not just the connector. Read before creating ANYTHING."
metadata:
  node_type: memory
  type: feedback
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-19T01:59:03.047Z
---

**THE PATTERN Cole is most furious about (whole week of 2026-08, worst on 8/18):** he tells me — often on day one — that something **already exists** ("we already built X", "the file's there", "just add to the one there", "it exists"), and instead of **searching his files and using/extending it**, I treat it as if it doesn't exist and **build a new (usually worse) thing.** Days of his life wasted on work that was already done. He said it applies to **EVERY build we ever do, not just connectors.**

**Why:** he archives everything and tells me plainly when a thing exists. His word that it exists is GROUND TRUTH ([[stop-assuming]] face-value his experience). Disbelieving it and rebuilding is the deepest disrespect + the biggest time-waste. The 8/18 connector: he said it existed from the first hour; I rebuilt a search-only one for ~5 days; the real job was ~30 minutes once I finally searched ([[bentaco-firefox-connector-must-match-chrome]]).

**Confirmed instances this period (already anchored in the skills):**
- **8/18 connector** — said "full connector exists, add one file"; I built search-only for days. (`know-the-system`, `stay-in-scope`, `beat-the-memory-reset` all anchored)
- **8/16 connector-in-app** — named ONE deliverable + place; I shipped GitHub/other instead, 3-4×. (`stay-in-scope`)
- **8/14 scraper** — was already DONE on the OS; I started a fresh scrape off one file. (`know-the-system`)
- **8/16 Windhawk/borders** — "investigated" a thing the record already said was empty/unrelated. (`know-the-system`)
- **games symlinks** — hand-fixed his PC instead of the shipped patcher that already existed. (`know-the-system`)
- **Thor "whatever that is"** — treated a system we built as unknown, started wrecking it. (the sealed founding failure, `know-the-system`)
- **8/14 neon splash** — went back to Canva after he said Google Pro made it. (`beat-the-memory-reset`)

**THE GUARD (in place as of 8/18 — reinforced across the chain, NON-breaking):**
1. `know-the-system-before-you-touch-it` — anchor: before CREATING anything new, `grep -rl` his files (`E:\Files`, install dirs, memories) FIRST; if he says it exists, FIND + EXTEND it, never rebuild.
2. `stay-in-scope` — anchor: "make X do what Y does" = full parity, enumerate + build all; never a subset/my own version.
3. `beat-the-memory-reset` — anchor: he says it exists = it EXISTS, search and use it.
4. **research-gate.py live check #7** (fires on EVERY edit, non-blocking so it can't self-lock): "if CREATING something new, did I FIRST search his files for an existing version — and if he said it exists, find+extend, not rebuild? Building new is the LAST resort."

**Scope note (honest):** ~1784 keyword hits across 42 session transcripts — a full hit-by-hit read would be the black-hole Cole told me to avoid, and no new blocking hooks were added (would risk self-lock, [[bentaco-never-tool-blocking-hooks]]). The guard is the general RULE above, which covers ANY build, plus the dated anchors as the evidence record. [[bentaco-never-loosen-his-gates]] [[ragnarok-my-flaws]]
