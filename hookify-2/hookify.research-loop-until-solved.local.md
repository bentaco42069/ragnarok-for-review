---
name: research-loop-until-solved
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> research-loop-until-solved -- keep digging until it is PROVEN solved; never break the loop or hand him a limit.
