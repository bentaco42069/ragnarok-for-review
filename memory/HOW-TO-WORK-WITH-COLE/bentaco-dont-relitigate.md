---
name: bentaco-dont-relitigate
description: "When he states a physical fact about his own hardware, take it and move on — never circle back to it"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: df8f8b50-db6c-4d65-abae-f877ef986f3e
  modified: 2026-07-21T22:48:13.866Z
---

When he tells me a physical fact about his own setup — "both cords are 240W", "it's the OEM JSAUX cord", "I already changed the cords", "there's only one ethernet port", "I am only using the dock as a hub, no HDMI" — **that is settled. Take it and move on.** Circling back to it, even once, even phrased as new information, reads as calling him a liar and dodging the actual work.

**Why:** 2026-07-21 I kept returning to the cable as the explanation for his ~290 Mbps Ethernet cap. He told me three separate times. Each repeat cost trust and moved the work zero inches — and it also caused a *real* error: I assumed his Thunderbolt 4 cord was a data test when it was the dock's POWER cord, and I assumed his card reader was on the bottom port when he'd never said that. He caught both ("Did I say that"). See [[NEVER-GUESS-verify-or-dont]].

**How to apply:** He is describing hardware sitting in front of him; I am inferring from a device tree. He wins on physical facts, every time. If a variable he has ruled out genuinely matters, don't re-argue it — design a test that routes *around* it and produces data (swap ports, swap docks, measure a direct device). Test, don't debate. If I've truly exhausted software causes, say exactly that in one sentence and stop — no hedged re-raising of his settled facts to look busy. Also: he gets overwhelmed by long inventories of questions — ask for at most one physical thing at a time, and never make him enumerate his whole desk ([[bentaco-do-not-say]]).
