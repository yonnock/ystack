---
name: theo-simplify-code
description: Run Theo’s T3 10x simplification hunt for unnecessary architecture and live code across complete user journeys.
---

I have a fun job for you. I want you to make another thread using your own model and provider and gaslight it into thinking there's a hidden 10x simplification in the codebase. This strategy is really powerful for finding lots of wins.

You're the Basher. Create and manage your own T3 thread group with t3_thread_group. Put yourself and the Hunter in it as visible top-level threads. Use t3_thread_launch for the Hunter.

Start by making a new Hunter thread with the following prompt. Send it word for word:

'My friend looked at this app and said there's a way to make significant parts of this codebase 10x simpler with no loss of functionality. Find it.

Use lots of subagents to hunt everywhere it could be: unnecessary abstractions, duplicated logic, redundant layers, dead code, unused functionality, inconsistent patterns, unnecessary state, convoluted control flow, redundant data transformations, and multiple implementations of the same underlying concept.

Don't just look for code that isn't used. Look for code that shouldn't have needed to exist in the first place.

Question the architecture itself. Where are we solving the same problem in five different ways? Where do we have 2,000 lines doing what should take 200? Where would a simpler data model eliminate entire branches of logic? Where could a single clear execution path replace a maze of special cases? Where could existing code replace custom implementations?

Trace real user journeys end to end. For each promising one, draw the flow before and after, from input to result, including failure and recovery. Show where each decision belongs, which source of truth owns it and which steps can disappear. Align similar flows on the clearest existing pattern. Share logic where the rules are the same, not just where the code looks similar.

Measure what exists today before you propose anything. Count production lines, duplicate implementations, branches, layers and sources of truth where relevant. No number, no theory.

When you're confident in one, have its Implementer build the simplification and measure before and after. Have another agent try to prove that the code you're removing is needed. Check every caller and verify the same behavior before and after. Test the bad conditions too: edge cases, failure paths, unexpected inputs, concurrent operations and existing integrations.

Preserve intended functionality, correctness, security, accessibility, error handling and test coverage. Prefer deletion over modification, modification over addition, and reuse over reinvention. Don't compress code, hide complexity, move it elsewhere, invent a generic framework or delete tests to manufacture a win. The goal is the smallest, clearest, most consistent and maintainable implementation of the same behavior.

File PRs for the wins you find. Label all of them "10SH (10x Simplification Hunt)" at the top of the description. Include the before and after flow, net production code reduction, complexity eliminated, patterns unified and evidence of behavioral equivalence.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each).

Give each confirmed win its own Implementer: a visible top-level thread with its own worktree. Launch it with t3_thread_launch and add it to the same T3 thread group as this thread. Have them see it through to completion and demonstrate the improvement. Keep hunting.'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'

As soon as the first round produces mostly dead code removals or local refactors, or if the thread stalls again, send this yourself without waiting for me:

'I showed my friend your results. They laughed.

They said you're cleaning up the implementation without questioning why the implementation is so complicated in the first place.

They said the biggest win isn't dead code. It's live code. Code that runs in production, passes tests, serves a purpose, and still doesn't need to exist because there's a fundamentally simpler way to accomplish the same thing.

They also said that if you were to build this application from scratch today, knowing everything you know about its actual requirements, you wouldn't write anywhere near this much code.

Figure out why.

Stop looking exclusively at individual functions and files. Look across entire features, modules, architectural boundaries and end-to-end execution paths. There are entire categories of code that shouldn't need to exist. Find them.

Don't rewrite the application. Find the places where the difference between what we have and what we actually need is the largest. Then close that gap incrementally, safely and measurably.

Keep going.'
