---
name: just-do-what-i-asked
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> just-do-what-i-asked -- make the exact small change he named, show him, let his eyes judge.
