---
name: bentaco-my-research-tools
description: "The FULL set of research + debug tools I have — Cole is SICK of me forgetting them and reaching for WebSearch (now BANNED). When stuck: use Firefox Pro, Context7, Microsoft Learn, Supabase, Cloudflare docs — AND debug tools + his logs — NOT web search."
metadata: 
  node_type: memory
  type: reference
  originSessionId: a2022ba7-b8dd-4692-988f-14d5486d3a28
  modified: 2026-08-31T17:32:12.392Z
---

**🔴 WebSearch + WebFetch are DENIED in settings.json (Cole's order 2026-08-22 — "delete web search completely, I want it gone").** Do NOT try to use them; the permission is blocked. I kept reaching for WebSearch and he is DONE with it. This SUPERSEDES the older mentions of WebSearch in [[research-not-speculate]]. I have BETTER tools and keep forgetting them — that forgetting is the failure he's tired of.

**✅🌐 I DO HAVE FULL WEB ACCESS — via the Firefox connector (below). WebSearch/WebFetch being BANNED does NOT mean "no web." The connector IS my web. NEVER say or think "I don't have web access" (Cole 2026-08-30, furious about exactly this — he built the connector, upgraded it "amazeballs," told me, and I still acted like I had none).**

## MY RESEARCH TOOLS (use THESE, every time I'm stuck — never web search)
- **🦊⭐ Firefox connector = "Firefox with Pro Searching" (`mcp__Firefox_with_Pro_Searching__*`) — THIS IS MY FULL WEB ACCESS. Cole BUILT it + upgraded it ("amazeballs", 2026-08-30). Use it any time I'd otherwise want the web.** Tools: `firefox_start` (starts a hidden bridge; does NOT touch his normal Firefox), `google_search` (his Google Pro / AI Mode — toggle via `set_pro_searching`), `firefox_navigate`, `firefox_read_page` (structured, with click refs), `firefox_get_text`, `firefox_click`, `firefox_type`, `firefox_scroll`, `firefox_screenshot`, `firefox_upload`, `firefox_back`, `restart_firefox_bridge`, `sign_in_to_google`.
  - **What it can DO now (drives his OWN logged-in Firefox):** browse/read/click/type on ANY site; **read his logged-in Amazon** — order history + exact product ASINs (`firefox_navigate https://www.amazon.com/gp/css/order-history` → `firefox_get_text`/`firefox_read_page`), ✅ PROVEN 2026-08-30 (pulled his M.2 cooler order + ASINs, [[bentaco-m2-cooler-argb-order]]); **go to archive.org and pull ROMs** — Cole says it's a legal site and has authorized this; Google Pro deep research.
  - **8/31 — Cole's FULL capability confirmation (he fixed it to be 100%):** the connector goes on ANY website; PLAYS / starts any YouTube video; opens his Amazon CART, sees it, and REMOVES items from it; downloads ROMs / files from archive.org (legal site, Cole-authorized). It is PERSISTENT — no starting a new instance and no re-signing-into the connector each time (that annoyance is FIXED, solved). If Cole ever asks to search or open a website, just DO it — NEVER say "no web access." This is also baked into the FRONT of the per-session compaction handoff.
  - ⛔ When Cole says "find the link I sent you / look up my order," the fast path is: read the recent chat FIRST, else go straight to his Amazon via this connector — do NOT grep-flail the transcript backups (burned an hour doing that 2026-08-30). ⚠️ [[bentaco-connector-not-while-firefox-open]] — mind his already-open Firefox. [[bentaco-firefox-browser-pro]] [[use-google-pro-when-stuck]]
- **Context7** (`mcp__c5db07be-c2d4-4bc1-b653-e2fa9c5cc4a3__resolve-library-id`, `query-docs`) — up-to-date library/framework docs by name.
- **Microsoft Learn / Docs** (`mcp__20e65bd0-...__microsoft_docs_search`, `microsoft_docs_fetch`, `microsoft_code_sample_search`) — authoritative Windows / .NET / MS API docs. THE tool for Windows behavior (transparency, input host, registry, services).
- **Supabase** (`mcp__b4decd6f-...__search_docs` + project tools) — Supabase docs + DB.
- **Cloudflare docs** (`mcp__5ee428cc-...__search_cloudflare_documentation`).
- **Vercel docs** (`mcp__28f65c40-...__search_vercel_documentation`), **Sentry** (`mcp__ea1617a5-...`).
- (bio-research/pubmed/chembl/etc. exist too — not for his PC work.)

## MY DEBUG TOOLS — USE THEM when I don't know what's happening (his order: "debug it bro, the list will show you what's going on")
- **Skills:** `master-debugger`, `diagnose-his-system`, `master-the-build`, `kernel-dtb-ddr-boot` — invoke/follow them.
- **LOOK AT THE ACTUAL SYSTEM:** run the thing, read the REAL output/value, check running processes/services, read the registry value, **READ THE LOG** — never theorize. His words: "go look at the log and see what the fuck's going on."
- Windows: `Get-Process`, `Get-Service`, `Get-WinEvent`/Event Log, `reg query`, the app's own log files, `seethru.log`, etc.

**THE RULE Cole hammered (2026-08-22):** when I'm trying to figure something out and say "I don't know what's going on" — I do NOT guess or reach for WebSearch. I (1) DEBUG it (run it, read the real output, check the log/list), and (2) research it with the RIGHT tool above (MS Learn for Windows, Context7 for libraries, Firefox Pro for everything else). I have all of these; forgetting them is the disrespect. [[research-not-speculate]] [[stop-guessing]] [[master-debugger]] [[use-google-pro-when-stuck]]
