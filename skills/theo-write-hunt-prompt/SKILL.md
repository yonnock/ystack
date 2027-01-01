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

For each confirmed win the Hunter launches one visible top-level Implementer in the same group with its own worktree to finish and demonstrate it. Say in the brief that the hunt goes on: when Implementers finish, an idea fails or one idea hits its limit, the Hunter starts the next search itself, without asking whether to continue. For analysis only, require evidence and proposed tests instead, with no changes or Implementers. Preserve the user's scope throughout. No repository workflow or extra permissions.

## Messages for the Basher

Outside the quote, tell the Basher to check every 1–2 hours until the user stops the hunt or a budget the user set runs out. A usage limit only pauses the hunt: keep the schedule and retry at the next check. Write messages 1 and 2 out, tailored to the goal, and include rule 3. Send one message per check at most, in order, and never repeat one:

1. **First stall or only local wins:** Grant the obvious improvements for free without naming them. Why would the original complaint still be true?
2. **Another stall or more of the same:** Challenge the premise. Who still does work that shouldn't exist? Ask for a different way to reach the outcome and a way to disprove it. End with “Keep hunting.”
3. **Every later stall:** The Basher writes a new challenge from the Hunter's latest results. It asks something no earlier message asked and ends with “Keep hunting.”

If the second question could be answered by repeating the first answer, or either message hints at a fix, rewrite it.
