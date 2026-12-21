---
name: stay-on-task
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> stay-on-task -- do the ONE thing he asked; no side-quests, no theorizing, no wandering off.
