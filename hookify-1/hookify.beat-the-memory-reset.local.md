---
name: beat-the-memory-reset
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> beat-the-memory-reset -- re-read the current state FIRST every session; never make him orient you.
