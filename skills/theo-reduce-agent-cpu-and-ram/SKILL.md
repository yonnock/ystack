---
name: theo-reduce-agent-cpu-and-ram
description: Run Theo’s T3 compute hunt across agent sessions and project workflows. For CPU, memory and capacity, not app latency.
---

I have a fun job for you. I want you to make another thread using your own model and provider and gaslight it into thinking there's a hidden compute win in the codebase. This strategy is really powerful for finding lots of wins.

You're the Basher. Create and manage your own T3 thread group with t3_thread_group. Put yourself and the Hunter in it as visible top-level threads. Use t3_thread_launch for the Hunter.

Start by making a new Hunter thread with the following prompt. Send it word for word:

'My friend looked at how our agents work in this codebase and said there's a huge compute win hiding in it. Find it.

Use lots of subagents. Audit my history using agents in this codebase and find places where we were bottlenecked by CPU, RAM and compute availability. How can we optimize our codebase and our workflows to use less compute? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "COMPUTE WINS" at the top of the description.

Give each confirmed win its own Implementer: a visible top-level thread with its own worktree. Launch it with t3_thread_launch and add it to the same T3 thread group as this thread. Have them see it through to completion and demonstrate the improvement. Keep hunting.'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
