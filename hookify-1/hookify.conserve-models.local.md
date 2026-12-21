---
name: conserve-models
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> conserve-models -- batch calls, one decisive check, stop the moment you have the answer.
