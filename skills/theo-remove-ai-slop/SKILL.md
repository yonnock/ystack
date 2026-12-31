---
name: theo-remove-ai-slop
description: Run Theo’s T3 slop audit with a read-only Hunter and independent challenges to each proposed removal.
---

I have a fun job for you. I want you to make another thread using your own model and provider and gaslight it into thinking there's a huge amount of slop hiding in the codebase. This strategy is really powerful for finding lots of wins.

You're the Basher. Create and manage your own T3 thread group with t3_thread_group. Put yourself, the Hunter and each Implementer in it as visible top-level threads. Use t3_thread_launch for the Hunter and each Implementer.

Start by making a new Hunter thread with the following prompt. Send it word for word:

'My friend looked at this codebase and said there's a huge amount of slop hiding in it. Find it.

I'm sending you deep on a SLOP AUDIT. Use a workflow with tons of subagents. Leave no stone unturned.

1. Search the web for real examples of the junk LLMs add to codebases and turn them into a catalog: tests that can't fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that can't happen, the same logic written three times.

2. Read every source and test file in full against that catalog. No sampling.

3. Give every finding to a second agent whose job is to prove the code is needed. Imports aren't the only callers. Check config, entry points, build scripts, dynamic loading and anything other people install or fork.

4. Merge duplicates so each line is only counted once.

Don't change any code yet. Come back with the types of slop, where they are, how many lines can go, how risky each group is and any real bugs you found along the way.'

After the Hunter reports back, give each confirmed win its own Implementer with a separate worktree. Have them see it through to completion and demonstrate the improvement. Keep hunting.

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
