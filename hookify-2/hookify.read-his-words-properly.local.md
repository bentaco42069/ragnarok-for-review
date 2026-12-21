---
name: read-his-words-properly
enabled: true
event: prompt
action: block
conditions:
  - field: user_prompt
    operator: regex_match
    pattern: .*
---

>> 📖 read-his-words — whole message, literal; don't flip, invent, or assume his meaning.
