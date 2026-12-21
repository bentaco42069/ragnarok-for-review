# SETUP & STATE

**In-app connector state:** the connector is INSTALLED in the Claude desktop app's connectors list (Cole's from-day-one want, next to "Claude in Chrome"). The server runs inside `claude.exe`; **only a FULL quit-and-reopen of the app reloads it** — a connector toggle does NOT. To consolidate: [[bentaco-firefox-connector-in-app-state]].

**One-time Google sign-in:** `launcher.js signInStart()` opens a VISIBLE Firefox on the connector's own `[REMOVED]` at the Google login page; Cole signs in himself (password never seen/stored); the login persists in that profile so later headless runs are already signed in. Say "sign in to Google" if it comes back signed out.

**Stable-URL plan (Cloudflare Worker):** the proven way to give the connector a permanent public URL without a domain = a Cloudflare Worker remote-MCP (`workers.dev/mcp`) + a Durable-Object WebSocket to a local PC agent running the real Firefox-Pro search. His Cloudflare account: [EMAIL REMOVED]. To consolidate: [[bentaco-connector-stable-url-cloudflare-worker]].
