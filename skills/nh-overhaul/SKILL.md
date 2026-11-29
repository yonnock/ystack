---
name: nh-overhaul
description: "Prepare a large change in three stages, each one HTML page the user acts on: a verified report from parallel analyses, a deck of decision cards that ends in a prompt, and a plan of work packages for approval. Read-only. Use when the user asks for an overhaul, a concept for a large change, the groundwork for a large refactor or a vague large issue, or for the deck or the plan of an overhaul already begun."
---

# Overhaul

An overhaul prepares a large change to one **target**. It runs in three stages. Each ends in one page and a stop: the user reads, answers, and orders the next stage or the build.

| Stage | The page | What the user does with it | Read |
| --- | --- | --- | --- |
| 1 Report | What is there, what is wrong, what could be, as numbered stages | Reads it, then orders the deck, or orders stages to be built straight away | [`REPORT.md`](REPORT.md) |
| 2 Deck | Every decision the report leaves open, as one card each, with a recommendation wherever the answer is not the owner's alone | Answers card by card and sends back the prompt the page writes | [`DECK.md`](DECK.md) |
| 3 Plan | Work packages for the phases to be built next, with every decision placed | Approves | [`PLAN.md`](PLAN.md) |

A new overhaul enters at stage 1. A later stage starts from the earlier stage's page, which carries its data. Read the file of the stage you are in, and follow that stage to its stop.

## Read-only

Read, build, test and measure. Tracked files, history, running services, deployments, data and the user's machine stay as they were. Beside that:

- builds and tests may fill the folders the repository ignores, such as dependencies and build output,
- a test may start a disposable service and stops it afterwards,
- a tool the work needs, such as a headless browser, is installed into a temporary directory,
- an experiment that needs code lives in a temporary directory outside the repository and is removed afterwards,
- the pages are saved as `PAGE.md` says.

## Sizes

Effort is S (up to a day of one developer's work), M (up to a week) or L (more), in all three stages.

## Agents

Each stage hands parts of its work to agents. Start the agents of one step all at once, each with a fresh context. Where the harness has no subagents, take the parts one after another, each from its brief alone. Every brief carries:

1. the target, the kind of change and the decision the overhaul serves, as stage 1 fixed them,
2. the commit the work is pinned to,
3. the Read-only and Sizes sections above, verbatim,
4. this agent's part, with every wish of the user it holds, word for word, and the other agents' parts,
5. stage 1's baseline and where the repository's recorded decisions stand,
6. the absolute path of the file that says what to return.

What the user said about agents, such as which model, how much effort or how many, binds every brief. Before a step starts its agents, tell the user their number, since the number is the cost.

## Checking

What a stage has drafted is tested by fresh agents who wrote none of it. A **checker** is briefed as above, and what it returns is set here. It gets the draft's items (the claims of a report, the cards of a deck, the packages of a plan), each with the place in the code or the outside source it rests on, and without the reasoning behind it. An absence names where it was looked for. The checker tests every item against the code at the pinned commit, by running it, or at the source that owns an outside fact, and answers per item: **confirmed**, **wrong** with the correction, or **not checkable**, naming what the test would have needed.

One checker takes about 70 items. A larger draft is split among several.

Apply the corrections and drop what rested on a wrong item. Test for yourself every correction that changes a heading, a figure in the head, a recommendation or a stage. A stage that has a validator runs it again afterwards. The not checkable items go into the page's section on what is not verified.

Done when every item has a verdict, and every not checkable one names what was missing. Keep two numbers for the hand-over: how many items were corrected, and how many of the corrections you tested yourself.

## Pages

[`PAGE.md`](PAGE.md) binds every stage's page: how it is built, what data it carries, how it is checked by rendering, where it is saved and what the hand-over says.

## After the stop

Building starts on the user's order and is not part of this skill. Whoever builds names the stage or package and the cards in each pull request, tests each finding against the code as it is then, and holds the build to what the report says must stay.
