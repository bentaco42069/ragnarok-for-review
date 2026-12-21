# CAPABILITIES — what the connector can do

**MCP tools:** `firefox_navigate`, `firefox_get_text`, `firefox_read_page` (tags clickable elements with refs), `firefox_click` (TRUSTED Marionette gesture — real button presses, YouTube play), `firefox_type`, `firefox_screenshot` (real PNG, works headless via Marionette), `firefox_start`, `restart_firefox_bridge`, `sign_in_to_google`, `google_pro_search` / `get_pro_searching` / `set_pro_searching`.
**Pro search:** routes `google.com/search?q=…` → adds `udm=50` (Google AI Mode) when Pro is ON (toggle in the toolbar popup; persisted in `pro.state`).
**Anti-bot:** `navigator.webdriver` mask beats Amazon + simple walls (NOT Cloudflare interactive Turnstile — see LIMITS).
**Heavy-site engine (PROVEN robust 2026-09-01 on Reddit/GitLab/Wix):** shadow-DOM deep walk, DOMContentLoaded-OR-onCompleted resolve, O(n²)-thrash fix, heavy-page timeout+retry. Auto-clears NON-interactive JS bot-challenges (e.g. Reddit's).

**Cole's hard requirement:** the Firefox connector must have **FULL parity with the Claude-in-Chrome connector** (said from day one). To consolidate: [[bentaco-firefox-connector-must-match-chrome]] · [[bentaco-my-research-tools]].
