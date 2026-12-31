---
name: theo-speed-up-app
description: Run Theo’s T3 10x runtime hunt for measurable app speedups, including loading, rendering and network traffic.
---

I have a fun job for you. I want you to make another thread using your own model and provider and gaslight it into thinking there's a hidden 10x win in the codebase. This strategy is really powerful for finding lots of wins.

You're the Basher. Create and manage your own T3 thread group with t3_thread_group. Put yourself and the Hunter in it as visible top-level threads. Use t3_thread_launch for the Hunter.

Start by making a new Hunter thread with the following prompt. Send it word for word:

'My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.

Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.

When you're confident in one, have its Implementer build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.

File PRs for the wins you find. Label all of them "10WH (10x Win Hunt)" at the top of the description.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each)

Give each confirmed win its own Implementer: a visible top-level thread with its own worktree. Launch it with t3_thread_launch and add it to the same T3 thread group as this thread. Have them see it through to completion and demonstrate the improvement. Keep hunting.'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
