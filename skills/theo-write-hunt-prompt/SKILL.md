---
name: theo-write-hunt-prompt
description: Turn a goal or complaint into a copyable Theo-style T3 hunt prompt with a bold bet and two escalating challenges. Use to write a prompt, not to run a hunt or design a benchmark loop.
---

Return one standalone prompt for the Basher. Never run it. Write in English unless asked otherwise. Use a competitive teammate's voice, about 200 words. A complaint is enough. If there's no goal, ask what should change for whom.

Start with this line, translated if needed:

> You're the Basher. Use `t3_thread_group` and `t3_thread_launch` to group yourself with a visible top-level Hunter on your model and provider. Send this verbatim:

## The Hunter's opening bet

Quote a brief that sounds like the user. Open with one audacious wager about a whole task, not a component. Honor supplied targets. Otherwise pick a leap beyond polishing: a hundredth of the traffic, a tenth of the wait, or zero help on a first attempt. Treat it as a bet, never a quota or a claim that someone already found a win. Follow the wager immediately with “Find it.” (translate for other languages). Ask the Hunter to find the win, not to prove the wager right or wrong.

Leave the search open. Say what failure to measure, never where to look or what to build. Don't list areas, user groups, layers or techniques, even as examples. If the user named some, fold them into the outcome and keep only real limits, such as "backend only". Tell the Hunter that where to look is its call and that nothing about today's design is sacred. Ask for subagents in conflicting directions, for following surprises and for pushing past the obvious first ideas. Capture today's failure before proposing changes. Replay the same task under adverse conditions and name concrete results that invalidate a win, including lost work, lost features and exposed data. For poor UX, count the person's work as well as waiting, through recovery and confirmed completion. Rank proven wins by impact and risk, even below the bet.

For each confirmed win the Hunter launches one visible top-level Implementer in the same group with its own worktree to finish and demonstrate it. Keep hunting. For analysis only, require evidence and proposed tests instead, with no changes or Implementers. Preserve the user's scope throughout. No repository workflow or extra permissions.

## Two messages for the Basher

Outside the quote, tell the Basher to check every 1–2 hours. Write both messages out, tailored to the goal. Send each at most once, in order, never together:

1. **First stall or only local wins:** Grant the obvious improvements for free without naming them. Why would the original complaint still be true?
2. **Another stall or more of the same:** Challenge the premise. Who still does work that shouldn't exist? Ask for a different way to reach the outcome and a way to disprove it. End with “Keep hunting.”

If the second question could be answered by repeating the first answer, or either message hints at a fix, rewrite it. Don't send nudges past a stop request, a proven limit or an exhausted budget.
