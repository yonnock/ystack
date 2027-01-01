---
name: single-source-of-truth
description: Use before changing code to find where a rule is defined, reuse it across callers and keep independent decisions separate.
---

If this rule changes tomorrow, where should you edit it?

1. Find the closest working example. Trace its callers to the code, schema
   or configuration that decides the behavior. Follow the project's existing
   pattern before introducing a new one.
2. Ask which uses must change together. Share the decision, not just similar
   code. A page size and an upload limit can both be 10 and change independently.
3. Give the rule one home. Reuse it directly or derive what callers need from
   it. Migrate affected callers and remove competing definitions. Prefer the
   simplest solution that works for today's callers.
4. Verify with a test or local example. Vary the rule in one place. Check
   that affected callers follow it and independent behavior stays the same.

Keep enforcement at each trust boundary. A form can show a limit from the
server, but the server must still enforce it.
