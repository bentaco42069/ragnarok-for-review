---
name: never-guess-research-or-ask
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> ⛔ never-guess — dig to proof (no web search); ask if still stuck.
