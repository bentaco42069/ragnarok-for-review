---
name: bentaco-firefox-connector-must-match-chrome
description: "Cole's core connector requirement (said from day one, repeatedly): the Firefox connector must have FULL parity with the Claude-in-Chrome connector — click, type, attach files, submit forms, interact with ANY page. NOT a search-only tool. Building search-only was the 7-day failure. Read before ANY connector work."
metadata:
  node_type: memory
  type: feedback
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-19T00:28:35.611Z
---

**Cole's requirement, said over and over and I missed it for 7 days:** the Firefox connector must do **EXACTLY what the Claude-in-Chrome connector does** — a FULL browser-control connector: **click, type, fill fields, attach/upload files, submit forms, interact with any page.** "Make the Firefox connector the same as the Chrome one" = full parity, not a subset.

**What I wrongly built (the failure):** a **SEARCH-ONLY** connector — `firefox_navigate` (open), `firefox_get_text` / `firefox_read_page` (read), `google_search`, `sign_in_to_google`. It has **NO** click, type, upload, or submit. So it can open a page and read it, but cannot *act* on it.

**Why it mattered / the cost:** the entire 7-day "get the connector submitted to Anthropic" saga failed at the finish because the **MCPB Desktop Extensions submission form** (a Google Form) requires filling fields + **attaching the `.mcpb` file** + clicking Submit — and the search-only connector physically cannot do any of that. Cole said from day one "it wasn't built right"; he was correct the whole time.

**THE FIX (correct spec for the rebuild — NOT done yet):** rebuild the connector's control layer on **Firefox Marionette (WebDriver)**, launched with `-marionette` (port 2828), instead of the RDP + temporary-add-on approach. Marionette CAN: find elements, click, sendKeys (type), **sendKeys a file path to a file `<input>` = upload** (an extension content-script CANNOT set a file input — browser security — which is exactly why the current build can't upload). New tools to expose: `firefox_click`, `firefox_type`/`firefox_fill`, `firefox_upload`, `firefox_submit`, plus keep navigate/read/search. Then it matches Chrome and can fill + submit forms itself. **Prove each capability by RUNNING it, never by claiming it** ([[bentaco-no-hollow-builds]]).

**Status:** the working SEARCH connector is real + on his GitHub (`firefox-bridge-for-claude`, commit 23e9764) and Pro search is proven. Full-control rebuild = OPEN. [[bentaco-firefox-connector-BUILT-AND-INSTALLED]] [[stay-in-scope]]
