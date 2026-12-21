---
name: bentaco-firefox-home-tiles-fix
description: "Cole's Firefox home-page shortcut TILES (across the top of the page you first open) wouldn't click - fixed 8/9. Root cause: browser.newtabpage.activity-stream.testing.shouldInitializeFeeds was false, so the TopSites feed never inits and the click->navigation routing is dead. Set it true (live, no restart)."
metadata:
  node_type: memory
  type: reference
  originSessionId: ee8ebb79-eb82-4687-b72a-2c8277aab304
  modified: 2026-08-09T10:17:08.490Z
---

# His Firefox home-page TILES not clicking — FIXED 8/9 (his own daily profile)

**Symptom (his words):** the row of shortcut/bookmark TILES across the top of the
page Firefox opens to — click them over and over, they don't go anywhere. His
normal Bookmarks Toolbar/menu bookmarks worked fine; only the on-screen home tiles
were dead. NOT "new tab" (my mislabel — he corrected me, sent a photo with an arrow).

**Root cause (found by reading prefs.js, not guessing):**
`browser.newtabpage.activity-stream.testing.shouldInitializeFeeds` was **false** in
`...\Profiles\5bpoh18m.default-release\prefs.js`. That flag stops activity-stream
from initializing its FEEDS; the TopSites feed is what turns a tile click into a
navigation, so tiles render (from cache) but clicks do nothing.

**Fix:** set it to **true**. Applied by editing prefs.js while Firefox was closed
(backup: `prefs.js.bak-tiles`); it took effect LIVE with no restart. Tiles click now.

**Dead ends ruled out first (so don't repeat them):**
- Prefs for topsites feed/enabled were at DEFAULT (not disabled).
- His extensions: `TWP - Translate Web Pages` ({036a55b4...}, has webRequest+<all_urls>)
  and `Translator` ([EMAIL REMOVED], contextMenus/storage only). I disabled
  TWP first on the permissions theory — DID NOT fix it (re-enabled it after; innocent).
- The bridge/automation instance is a SEPARATE isolated profile and has NOTHING to do
  with his daily-profile tiles - do not conflate them (Cole rightly called that out).

**How to edit his profile safely:** Firefox must be fully CLOSED (it rewrites config
on exit). Verify no firefox.exe uses `default-release` (the headless automation
instance uses `auto-profile` and is fine to leave running). Back up before editing.

Related: [[bentaco-firefox-browser-pro]] [[bentaco-firefox-bridge-DONE]]
