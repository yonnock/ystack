# Stage 1: Report

The report studies the target through several **lenses** and ends in numbered stages a person can order work from: "do stages 1 and 2, skip 3".

## 1. Fix the target

From the conversation and the repository (its agent instructions, README, recorded decisions, open issues on the target, pictures of its present state), write:

- **Target**: the product, area or module under study.
- **Kind**: an overhaul of what exists, a concept for something new, a refactor or a migration.
- **Decision**: what the user will decide with the report in hand.
- **Wishes**: everything the user asked to learn, one line each.

Ask only when the target itself is unclear, and then one question. Done when the four stand.

## 2. Establish the baseline

Install what the repository documents, then run its documented build and the tests that cover the target. Record each command with its result and duration, the commit, and the plain counts that size the target (files, lines, tests). A documented command that fails or runs nothing is the report's first finding.

Done when every documented check has run, or stands recorded with the error that stopped it or the Read-only reason it was left alone.

## 3. Choose the lenses

A lens is one angle with one question, held by one agent. Choose five to seven, fewer only when the user asks for a smaller run. Every wish belongs to exactly one lens. Three lenses are fixed, whether wished for or not:

- **Inventory**: what the target does today, with locations, including what its documentation omits. For a concept for something new: what exists that the new thing builds on, touches or replaces.
- **Review**: an independent read for defects in robustness, security and correctness.
- **Outward**: how comparable products and prior art solve this, each with the product or source that does it, what the official documentation of the platform in use says, and which new capabilities follow from both. This lens owns the catalogue of new ideas unless a wish has a lens of its own for it.

Choose the rest from the wishes and from what the decision needs: interface and wording, first run and setup, performance, structure of the code, data model, operations, accessibility, cost, or a larger alternative such as a rewrite or another platform.

Done when every lens has a question no other lens answers, and every wish has its lens. Tell the user which lens holds which wish, then go on.

## 4. Run the lenses

One agent per lens, briefed as SKILL.md's section on agents says, with [`LENS.md`](LENS.md) as the file that says what to return.

Done when every lens has returned every part `LENS.md` sets, and its *Covered* list reaches every part of the target its question touches, and every wish it holds is answered. Ask a lens again when its list has holes, a wish is left out, or a finding lacks its location or its consequence.

## 5. Draft the report

Write the page yourself, to the sections below and to `PAGE.md`: weighing the lenses against each other, the concepts and the order of the stages are the lead's work.

Done when every section below is filled from the lenses and the baseline, and every finding of high severity stands in a chapter and in a stage.

## 6. Check the draft

A **claim** is any statement of fact the draft carries: a number, a behaviour, a location, an absence, a fact from outside. Number the claims as they stand in the draft, in its order, since merging the lenses adds errors of its own, and have them checked as SKILL.md's section on checking says. Their count goes into section 11.

## 7. Render, fix, hand over

Follow `PAGE.md` for the rendering loop, the saving and the hand-over. The hand-over of this stage adds the thesis and the stages as a numbered list, and says that the user can order stages to be built or ask for the deck. Then stop.

## How the report reads

- **Headings are claims.** "From fifteen steps to eight, without a terminal" tells the reader the result; "Setup" tells them the topic.
- **Numbers carry the argument.** "15 steps, 4 of them in a terminal" where a draft says "setup is complicated".
- **Every weakness names its consequence**: what a user or an operator loses because of it.
- **Today stands beside tomorrow.** Whatever the report proposes is shown next to the present state, in the same form: screen beside screen, structure beside structure, step count beside step count.
- **Size, never dates.** Effort is S, M or L, and the report names no calendar time.
- **Only confirmed claims appear as fact.** A claim the checker could not test is marked where it stands and listed again in section 11.

## Sections, in this order

1. **Head.** Target, date, commit, and the baseline's counts as a row of figures. Under it the thesis: one sentence that says where the target is strong and where the work lies.
2. **The most important.** Three to five points a reader with one minute takes away: what is strong, what is weak, what to do first.
3. **One chapter per lens.** The heading is the lens's verdict. After the opening `PAGE.md` sets: the present state, what is good, the findings as a table (severity, finding with its location, consequence, fix, effort), its proposals, its alternatives with the one it would take, and the recorded decisions it would overturn. The inventory chapter comes first.
4. **What must stay.** The strengths from all lenses as one list of conditions, with their measures. Every concept and every stage is held to this list.
5. **Concepts.** Two or three ways to solve the whole, far enough apart that choosing between them is a real decision. Each with a sketch beside the present state, its precedent from the outward lens, its price in the measures of section 4, and every recorded decision it overturns, with the reason. Then one recommendation, what it takes over from the others, and the risk it still carries.
6. **The recommended concept in detail**, exact enough to build from. For an interface: type sizes, spacing, radii, one meaning per colour, and the new order as one rule plus a tree of what lives where. For code: the target structure, the contracts between its parts, and the path from here to there.
7. **What comes next.** The proposals of all lenses in one table, ranked by gain against effort, with the bold bets set apart.
8. **What stays unbuilt.** The rejected ideas, each with its reason.
9. **Measure first.** The lenses' open questions as experiments with their durations: what nobody knows yet. A stage that depends on one says so.
10. **Stages.** Numbered, ordered by gain against effort, the small things with large effect first, and built from the lenses' own paths: where two disagree, say which you followed. Each stage has a name, its items, its size as the count of its items per size ("4 S, 2 M"), the stages it depends on, what only the user can provide (an account, a device, a decision, time at the real thing), and the result that confirms it or stops it.
11. **How this report was made.** The lenses, the checker and how many claims it corrected, every command that ran with its result and duration, and what was left alone under Read-only. Then **what is not verified**: every claim in the page that stands without the checker's confirmation, and why. Then the sources.
