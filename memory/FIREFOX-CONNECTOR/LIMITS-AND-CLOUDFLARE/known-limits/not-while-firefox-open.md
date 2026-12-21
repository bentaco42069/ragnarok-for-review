# Known limit — don't drive the connector while Cole's MAIN Firefox is open

Firefox allows one instance per profile. Calling the connector's `firefox_navigate`/`firefox_start` to open/drive Firefox **while Cole's own Firefox is already running** collides and pops a red **"Firefox is already running, but is not responding"** error ON HIS SCREEN. To verify page/theme changes, have **Cole restart HIS Firefox and look** (his eyes = the show-me loop) — don't open Firefox for that. The connector's hidden-search path is fine (its own isolated profile); it's a visible-navigate collision. To consolidate: [[bentaco-connector-not-while-firefox-open]].

(Other limits live in the master §5 — the Cloudflare "verify you're human" wall — and in the session-saves.)
