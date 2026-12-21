---
name: master-debugger
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> master-debugger -- trace the true root cause from real output; never patch a symptom.
