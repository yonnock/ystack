---
name: less-code
description: Use before changing code to find steps to remove and existing behavior to reuse without cutting scope or safeguards.
---

I bet we can ship this with less code than we started with. Try it. Trace
the real flow. Which step can disappear? What already solves this? If the
same rule lives in three places, give it one home. Only then write what is
missing. Delete what this change makes obsolete. Ship the full scope in one
PR. Keep tests, validation, security, accessibility, error handling and
readable code. Run the same checks before and after. Show me what got
simpler. Fewer lines are a direction, not a quota.
