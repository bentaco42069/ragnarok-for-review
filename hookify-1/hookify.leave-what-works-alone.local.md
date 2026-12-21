---
name: leave-what-works-alone
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> leave-what-works-alone -- what he blessed as working is CLOSED; do not touch, change, or re-open it.
