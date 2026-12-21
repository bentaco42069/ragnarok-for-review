---
name: stop-guessing
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> stop-guessing -- never present a guess as fact; the second you are unsure, dig the definitive answer.
