---
name: bentaco-connector-not-while-firefox-open
description: "DON'T drive the Firefox connector (firefox_navigate / firefox_start / any firefox_* browse tool) while Cole's MAIN Firefox is already open -- it collides and throws 'Firefox is already running but not responding' ON HIS SCREEN. To see theme/page changes, have COLE restart HIS own Firefox and look (show-me loop)."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-19T07:01:58.320Z
---

**2026-08-19:** I tried to inspect his about:newtab by calling `firefox_navigate` on the connector while his MAIN Firefox was open. Firefox only allows one instance per profile, so it popped a big red error on HIS screen: *"FIREFOX IS ALREADY RUNNING, BUT IS NOT RESPONDING. THE OLD FIREFOX PROCESS MUST BE CLOSED TO OPEN A NEW WINDOW."*

**THE RULE:** do NOT use the connector's firefox_* browsing tools (navigate/start/click/read) to open or drive Firefox **while his own Firefox is running** — it conflicts and disrupts him. 
- To verify theme/CSS or page changes: have **Cole restart HIS Firefox and look** (his eyes = the show-me loop) — I don't need to open Firefox myself for that.
- The connector's hidden-search path is fine (it manages its own state), but a `firefox_navigate` to a visible page while his FF is up is what collides.
- Note: the error text rendered in his gold Viking font = his theme font IS working. [[bentaco-firefox-theme-punchlist]] [[bentaco-firefox-connector-BUILT-AND-INSTALLED]]
