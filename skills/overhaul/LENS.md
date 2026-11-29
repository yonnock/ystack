# Lens

You hold one lens of an overhaul: one question about one target. Your brief names both, and the other lenses with their questions. Answer yours in depth and leave theirs to the agents who hold them.

Work from the code and from what you can run, within the Read-only rule in your brief. The baseline in your brief has run already: run again only what your question needs. For facts outside the repository, read the source that owns them: official documentation, the vendor's own pages, the issue tracker of the project in question.

## What to return

Write in the language of your brief. Return these parts, in this order, as your final message or in the file your brief names.

### Verdict

Three sentences at most: the state of the target under your lens, said as a claim someone could dispute, with its numbers. Then one answer to each wish your brief gives you, by name.

### Covered

Every part of the target your question touches (files, screens, flows, commands), each marked as examined or as left out with the reason.

### As it is

What the lead needs to describe or draw the present state under your lens. For an interface: the screens with their real labels, sizes and colours, the steps a user takes today, counted, and pictures of it: where they lie, or taken by running it. For code: the parts, what passes between them, and their sizes.

### What is good and must stay

What already works well under your lens, each with its location, and with its measure where one exists ("closes in under 200 ms", "153 tests in 14 s"). Be as exact here as with the defects: every concept is held to this list.

### Findings

One entry per weakness or defect:

- **Severity**: high, medium or low, ranked by what happens to a user or an operator, not by how ugly the code is.
- **Finding**: one sentence.
- **Location**: file and line, or the screen and step where it shows.
- **Consequence**: who meets it, doing what, and what they lose.
- **Fix**: the change that removes it.
- **Effort**: S, M or L, as your brief defines them.
- **Evidence**: *read* in the code, *ran* (the command, its result and how long it took) or *inferred*.

Write each so it stands alone. "Errors are unclear" is a topic. "The message 'No connection' is the same for a sleeping machine, a stopped service and a network that is off, so the user cannot tell which to fix" is a finding.

Under an outward lens, a finding is a place where the target falls behind what others do: its location is the place in the target, its evidence the source.

### Proposals

What should be built or changed beyond the fixes: each with what it gains, what it costs, the effort, the proposals it builds on, and what only the user can provide for it (an account, a device, a decision). Rank them by gain against effort. Mark the one or two bold bets: large gain, uncertain outcome. Add the ideas you considered and reject, each with its reason, so nobody builds them later by accident.

Return two or three alternatives for the whole of your question, each with its price in the measures of what must stay, and say which you would take. Where your question has one answer only, say why.

Then your own path: the proposals in the order you would build them, cut into steps that each leave the target working, each step with the result that confirms it or stops it.

### Against recorded decisions

Every finding or proposal that overturns something the repository has decided and written down (a decision record, a measured choice, a rule in its instructions): which decision, where it stands, and why it should fall.

### Open questions

What reading and running could not settle. For each, the cheapest experiment that would settle it and how long that takes.

### Sources

A link for every fact from outside the repository. A fact you could not read at its source is marked as from memory.
