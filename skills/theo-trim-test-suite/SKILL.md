---
name: theo-trim-test-suite
description: Run Theo’s T3 test suite hunt to measure flakes, keep regression catchers and remove low-value tests.
---

I have a fun job for you. I want you to make another thread using your own model and provider and gaslight it into thinking there's a hidden win in the test suite. This strategy is really powerful for finding lots of wins.

You're the Basher. Create and manage your own T3 thread group with t3_thread_group. Put yourself and the Hunter in it as visible top-level threads. Use t3_thread_launch for the Hunter.

Start by making a new Hunter thread with the following prompt. Send it word for word:

'My friend looked at this test suite and said there's a huge win hiding in it. Find it.

The tests in this repo are slow, flaky and full of junk. I want a purge. I bet half of them could go and nobody would notice.

Get a baseline first: total test time, CI wall time and how often CI fails for no good reason. Run the full suite 10 times to catch the flakes.

After that, I want you to hunt through all the CI failures we've had in real PRs and my own agent use locally over the last 30 days. Find tests that actually caught mistakes or prevented regressions. Flag those as "good tests"

Then use a workflow with a swarm of small, cheap agents to mark remaining tests as keep, trim or delete. Delete tests that can't fail, repeat what the types already prove, test the framework instead of our code or check that a removed feature is still gone (yes those really exist).

Don't come back until you have PRs with before and after numbers. If CI wall time didn't drop, find out what's holding it up and fix that too.

Give each confirmed win its own Implementer: a visible top-level thread with its own worktree. Launch it with t3_thread_launch and add it to the same T3 thread group as this thread. Have them see it through to completion and demonstrate the improvement. Keep hunting.'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
