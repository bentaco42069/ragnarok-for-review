---
name: never-fake-only-real
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> ⛔ never-fake-only-real — real fixes only; nothing painted-on, stubbed, or "done" unrun.
