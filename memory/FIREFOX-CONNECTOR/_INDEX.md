# FIREFOX-CONNECTOR

Dedicated home for Cole's **Firefox connector** ("Firefox with Pro Searching for Claude"). Created 2026-09-01 — it had been scattered across `ENVIRONMENT-TOOLING/`. **START at the master.**

## Files
- **[FIREFOX-CONNECTOR-MASTER.md](FIREFOX-CONNECTOR-MASTER.md)** — the master; read FIRST. What it is, architecture, capabilities, proven state, the Cloudflare limit, restore method, and the consolidation TODO.

## Subfolders
- **BUILD/** — source of truth (`E:\Files\FirefoxProSearch-MCPB\`), the MCPB, the 6 fixes, the real-Firefox `ClaudeFirefoxBridge`.
  - `source-and-fixes/`
- **CAPABILITIES/** — what it can do (navigate/read/click/type/screenshot/Pro-search/heavy-sites); the Claude-in-Chrome parity requirement.
- **SETUP-STATE/** — in-app connector state, the stable-URL (Cloudflare-Worker) plan, one-time Google sign-in.
- **LIMITS-AND-CLOUDFLARE/** — the Cloudflare "verify you're human" wall + the proven restore method.
  - `known-limits/` — e.g. don't drive it while Cole's main Firefox is open (profile collision).
  - `session-saves/` — dated per-session saves. Newest: **[2026-09-01-cloudflare-and-heavy-sites.md](LIMITS-AND-CLOUDFLARE/session-saves/2026-09-01-cloudflare-and-heavy-sites.md)**.

> ⏳ **TODO (tomorrow, Cole's ask):** consolidate every existing connector memory (listed in master §7) into these subfolders, leaving redirects so there are no redundant duplicates.
