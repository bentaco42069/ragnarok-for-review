---
name: stop-assuming
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> stop-assuming -- confirm WHICH thing he means; take his words at face value, never recast what he said.
