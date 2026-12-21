---
name: no-revert
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> no-revert -- never overwrite working work; prove it wrong against the newest record first.
