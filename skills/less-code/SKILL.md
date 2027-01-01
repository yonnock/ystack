---
name: less-code
description: Use before changing code to find steps to remove and existing behavior to reuse without cutting scope or safeguards.
---

Make the next change easy. Fewer lines are a direction, not a quota.

1. Trace the real flow. Which step can disappear? Find the closest working
   example. Reuse what solves the problem and follow the project's patterns.
2. Ask what must change together. Give each rule one source of truth and
   derive the rest from it. Keep similar code separate when it can change
   for different reasons. A page size of 10 and a file limit
   of 10 are different rules.
3. Choose the simplest solution that covers the full request. Write only
   what's missing. Remove obsolete paths. Add an abstraction only when it
   makes today's callers simpler.
4. Test the design. If the rule changes tomorrow, where would you edit it?
   If several callers must each be taught the new rule, move that decision
   to one place.

Keep tests, validation, security, accessibility, error handling and readable
code. Run the same checks before and after. Show what got simpler.
