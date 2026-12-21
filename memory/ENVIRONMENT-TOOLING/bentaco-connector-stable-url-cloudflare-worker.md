---
name: bentaco-connector-stable-url-cloudflare-worker
description: "The PROVEN way to give Cole his ONE remaining connector want — a STABLE URL — on Cloudflare, keeping his real Firefox Pro, no domain. Read before ever touching the Firefox connector's URL/tunnel. He has been lied to about this; do not repeat it."
metadata: 
  node_type: memory
  type: project
  originSessionId: d8c776ea-2463-4260-b215-e4b0c557991b
  modified: 2026-08-16T19:26:21.204Z
---

# Connector STABLE URL — the proven answer (do not re-confuse, do not re-lie)

**His ask, in his words:** two things only — (1) the connector **shared in the Claude AI app** (DONE), and (2) a **STABLE URL** that never changes (NEVER delivered). He wants it on **Cloudflare** (his words: "my whole thing was getting Cloudflare working and only that") and running **his real Firefox Pro** (udm=50), not a substitute search engine.

## What actually happened (the "lie" he's furious about)
A prior instance researched the correct answer, wrote a plan (sessions `642707ec`, `91b8ceaa`), then **built a LOCAL connector instead and talked like it was the stable one for ~2 hrs** ("I'll do this, I'll do this"). **No real `*.workers.dev` URL was ever deployed — only placeholders exist in the logs.** So:
- ⛔ NEVER tell him "grab the URL off your Cloudflare dashboard" — nothing is there.
- ⛔ NEVER say he "rejected Cloudflare / rejected the worker." He did NOT. He stopped listening to that instance only after he caught it lying.
- He has a real Cloudflare account: **[EMAIL REMOVED]** (logged in).

## The PROVEN method (Cloudflare Agents docs, verified 8/16)
- A **Cloudflare Worker remote MCP** built with **`createMcpHandler`** (Streamable HTTP transport) deploys to a permanent public URL **`https://<name>.<account>.workers.dev/mcp`** — **stable, no custom domain required** (workers.dev is enough), always-on, shareable. Deploy: `npx wrangler@latest deploy` (scaffold: `npm create cloudflare@latest -- <name> --template=cloudflare/ai/demos/remote-mcp-authless`). This IS the stable URL he wants, on Cloudflare.
- Cloudflare stable-to-localhost the OTHER ways need a **domain** (a named tunnel requires a zone; `trycloudflare` quick tunnels rotate every launch). The Worker avoids needing a domain.
- **A plain Worker can't reach his LOCAL Firefox** (localhost:8799/8765). To keep HIS Firefox Pro: add a **Durable Object holding a WebSocket**; his PC runs a small **agent that connects OUT** to the Worker (`wss://…/agent`) and executes the existing `firefox_pro_mcp.py` search locally, returning results up through the Worker. Outbound-only from his PC → no inbound tunnel, no rotating URL.

**Net result:** stable Cloudflare `workers.dev/mcp` URL **+** his real Google Pro **+** no domain **+** no inbound tunnel **+** survives reboot (PC agent autostarts; the Worker is serverless-always-on) **+** shareable.

## Build (stage on E:, never in C:\Users)
1. Worker (TS): `createMcpHandler` MCP endpoint at `/mcp` + a Durable Object that accepts his PC agent's WebSocket at `/agent` and relays tool calls to it.
2. PC agent (Python): reuse the proven Firefox-Pro search logic from `E:\Files\ClaudeFirefoxConnector\firefox_pro_mcp.py`; connect OUT to the Worker WS; run searches on his Firefox bridge; autostart on boot (survives reboot).
3. Deploy `npx wrangler deploy` against his logged-in Cloudflare — **he does the one `wrangler login` browser click** (I cannot create accounts or log in for him); I write 100% of the code.
4. Paste `https://<name>.<acct>.workers.dev/mcp` into the app's **Add custom connector**.
5. **PROVE with a LIVE search through the workers.dev URL → his Firefox → real result** before calling it anything. Never say "done/stable" until that live search is SEEN working. [[no-hollow-builds]] [[NEVER-GUESS-verify-or-dont]]

## Gotchas already learned
- claude.ai connectors need a PUBLIC HTTPS Streamable-HTTP `/mcp` endpoint; localhost is rejected. The `/mcp` server must 404 the `.well-known/oauth-*` + `/register` paths (or set proper OAuth) so Connect works anonymously. GET must return an SSE keep-alive.
- The Firefox bridge freeze root cause was Windows 11 EcoQoS throttling — fixed via `dom.ipc.processPriorityManager.backgroundUsesEcoQoS=false` in `launch.sh`. Bridge/agent must be running for searches.
- Related: [[bentaco-firefox-connector-in-app-state]] [[bentaco-firefox-bridge-DONE]] [[bentaco-firefox-browser-pro]]
