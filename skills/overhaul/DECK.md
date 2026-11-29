# Stage 2: Deck

The deck turns the report into decisions. The user answers one **card** at a time, and the page writes a prompt that carries every answer into stage 3. A report recommends; only the deck records what the user wants.

It starts from the report's page, whose data names the target, the commit and every item by id. If the repository has moved on from that commit, say so and work from the new one.

## 1. Sort the report's items

Every proposal, alternative, open question and rejected idea of the report goes to one of two places.

A **standing line** is taken as the report recommends, one line each:

- a proposal the report recommends, of size S or M, without a serious catch,
- what the report itself defers or rejects, kept as deferred or not built, unless it is of size L or one of the user's wishes asks for it.

Everything else is a **card**: a choice between alternatives, an open question, a proposal of size L or with a serious catch, and a deferred or rejected idea the list above excludes. One card per decision, not per finding: items that one action settles share a card. Every topic has one owning card, and others point to it by id.

Aim for about 30 cards. Past that, merge: the cards one stage of the report settles become one card for that stage, with its items listed on it. A card never moves to the standing list to reach the number.

Then fix, for every card, its id, stack, kind and the report items it covers, and for every standing line its id.

Done when every item of the report is placed once, and every alternative, open question and proposal of size L is on a card.

## 2. Add the principles

A plan rests on premises no report states. Write one card for each that this project leaves open:

- **Audience**: who uses or calls the target.
- **Scope**: how much of the report the first plan covers.
- **Order**: what is built first, and whether to measure before building.
- **Constraints**: the policy on dependencies, the limits of the platform, what stays off limits.
- **Means**: what the user must own or provide, such as accounts, money, devices, time.
- **Delivery**: how changes are cut into pull requests, the bar for tests, what runs in CI.
- **Recorded decisions**: whether earlier ones may fall, and on what evidence.
- **Trackers and disclosure**: whether open issues follow the decisions, and whether the report may be published.

Find them in the agent instructions, the decision records, the issue tracker, the licence and the repository's visibility. A premise those already settle becomes a standing line, with its source.

A principle is a choice with a recommendation. Where only the owner can know the answer, as with the audience or the means, it is an owner question.

Done when each of the eight is a card, a standing line with its source, or noted with the reason it does not apply here.

## 3. Write the cards

Write this run's schema file: the section "The card" below word for word, the deck's stacks, its types of drawing with their parameters, and the list of all cards and standing lines as steps 1 and 2 fixed them. It is the file the authors' briefs name. Add a script that validates card files against it: fields complete, ids as fixed, every entry of `needs` and `excludes` resolves, owner questions carry no recommendation, every report item is placed once.

Then one agent per stack writes its cards, as SKILL.md's section on agents says. Meanwhile build the page's shell and the library of drawings.

Done when every card file passes the validator.

## 4. Check the cards

Have the cards checked as SKILL.md's section on checking says, against the report and the code. The usual faults: wording surer than its evidence, and a recommendation the report never made that is not marked as derived.

## 5. Build, render, operate, hand over

Build the page as below and as `PAGE.md` says. Operating it is part of the check: answer cards by key, by button and by swipe, undo one, trigger each kind of warning, flip a standing line, write a note, export and import the state, then generate a prompt and read it.

Done when every way of answering listed under "The page" works, the console is clean, and a generated prompt holds every card and every standing line by id.

The hand-over of this stage adds how many cards and standing lines there are, and how long answering takes at about half a minute a card. Then stop.

## The card

- **id**: stack and a short slug, stable. The prompt and the plan refer to cards by it.
- **stack**: the group it is answered in.
- **kind**: a *proposal* (yes, no, later), a *choice* (two to four options, each with what it costs), or an *owner question* (a choice only the owner can make).
- **title**, and a **tl;dr**: one sentence that says more than the title.
- **eli5**: two sentences a person outside the field can follow, by an everyday comparison.
- **today**, with its location. **proposal**. **catch**: the strongest argument against.
- **recommendation**: the answer, the reason, and its **basis**: a section of the report, a place in the code, or *derived*, meaning it is the lead's own judgement. An owner question has none.
- **effort**: S, M or L. **gain**: high, medium or low, by what a user, an operator or a maintainer wins. On a choice, each option has its own.
- **needs** and **excludes**: lists whose entries are a card's id, a card's option as `id:option`, or a standing line's id. On a choice, each option has its own.
- **drawing**: one per card, a type from the library with its parameters. It shows what the text can only describe: before and after, a flow, steps, a comparison, a figure with its unit, a tree. Motion where it explains, still for whoever asks the system for less motion.
- **ref**: the ids of the report's items it covers.

## The page

- **One card at a time.** Answered by key, button or swipe: yes, no, later; a number for an option; one key takes the recommendation. Undo, skip, and a note on any card.
- **Order**: owner questions first, then the cards others need, then stack by stack.
- **Warnings on the spot**: an answer whose `needs` is answered otherwise, two answers that exclude each other, an owner question skipped or changed while cards that need it are answered.
- **A running sum** of everything answered yes or chosen, by size.
- **The last screen**: every answer, open to revision; the standing list in full, the larger lines first, each with a switch between as recommended and its opposite, and a flip runs the same warnings; then the prompt, to copy or to download.
- **State** is kept in the browser and can be exported and imported as a file.

## The prompt the page writes

In the user's language, in this order:

1. The order: write the plan, stage 3 of this overhaul, from the report and these decisions, and change nothing in the code before it is approved.
2. The basis: the report and the deck by the paths they were saved under. "My decisions and notes come before the report."
3. One line of counts: answered, taken from the standing list, open, differing from the recommendation, with a note.
4. **Where I differ from the recommendation**, first, since only these lines overrule the report: id, title, my answer, the recommendation, my note.
5. Owner questions and choices, by stack.
6. Yes, later, no: one line per card with its id.
7. The standing list as taken, marked as not looked at one by one, with every flipped line named.
8. What is open, with the recommendation.
9. The closing request, for the push-back `PLAN.md` opens with: before planning, say which of these decisions you would strongly advise against, and which contradict each other.
