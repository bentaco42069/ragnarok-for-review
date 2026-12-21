---
name: stop-selfcheck
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> Before ending this turn, self-check against Cole's rules - fix any "no" before you stop:
- Did you RESEARCH to the definitive answer instead of speculating / guessing / hedging / theorizing?
- Did you do EXACTLY what Cole asked - the one thing, nothing extra, did not touch the other side?
- Did you ACTUALLY LOOK at the real output / data / file / screenshot to confirm it works - actual vs expected?
- Did you avoid reverting anything already working, and read the NEWEST-dated info first?
- If something now works, did you BAKE + SAVE it into source AND memory so a reset cannot lose it?
