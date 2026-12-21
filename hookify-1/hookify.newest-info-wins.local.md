---
name: newest-info-wins
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> newest-info-wins -- find the newest-dated info; never act on stale data and revert what is already right.
