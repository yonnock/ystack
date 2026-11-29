# Stage 3: Plan

The plan places every decision and cuts the phases to be built next into **packages**, each one pull request. The user approves it before anything is built.

It starts from the report, the deck's page with its cards and standing lines, and the prompt carrying the user's answers. Without a deck, the user's order of stages from the report takes the place of the answers, and step 1 covers the report's recommendations instead.

## 1. Push back first

Read the cards behind every answer that differs from the recommendation and behind every note, and the repository as it is now. Then tell the user:

- which decisions you would strongly advise against, each with its reason, what it breaks among the other decisions, and what you propose instead,
- which decisions contradict each other, or carry a note that wishes for what the answer rules out,
- what you would reconsider but will plan as decided,
- the questions you need answered, worded so that "as proposed" is a complete reply.

Test the outside facts you lean on at their source, or mark them as from memory. Then wait. Done when the user has answered.

## 2. Place every decision

Pin the work to the repository's head as it is now, and note where that differs from the report's commit.

Write the **guardrails**: the answers that bind every package, such as audience, constraints, the bar for tests and how changes are cut.

Cut the work into phases by the order the user chose. The phases their answer on scope puts first, as step 1 left it, are the ones approved now. A phase holds about 15 packages at most, and a larger one is split.

Then the **ledger**. Every card and every standing line gets exactly one place:

- a **package** of a phase approved now,
- **outlined**, in a later phase,
- **deferred**, with a condition for coming back that someone can test,
- **not built**, with one sentence.

A later phase is an outline only: its goal, its cards, what it depends on, and the measurement or event that confirms it or cuts it.

Last, fix for every package its number, title, theme and cards. A theme is a part of the target one author can hold, usually one of the deck's stacks.

Done when the ledger holds every card and every standing line once.

## 3. Write the packages

Write this run's schema file: the section "The package" below word for word, the guardrails, and the list of all packages as step 2 fixed them. It is the file the authors' briefs name. Add a script that validates package files against it: fields complete, numbers as fixed, the ledger complete, every entry of `needs` resolves, the dependencies free of cycles.

Then one agent per theme writes its packages, as SKILL.md's section on agents says. Each reads every file it names at the pinned commit.

Run the validator across all themes. Break every cycle it finds and record how. Done when the validator passes and each dependency between themes stands on both sides.

## 4. Check the packages

Have the packages checked as SKILL.md's section on checking says, against the code and the platform's documentation. Collect what the checkers find the report got wrong: it goes into the page.

## 5. Write, render, hand over

Write the page to the sections below and to `PAGE.md`. The hand-over of this stage states what a yes commits to, the questions that need an answer before the start, and what the user must provide. Then stop.

## The package

- **Number** `phase.nn`, the one way packages are referred to, and a **title** that states the result.
- **Goal**: one sentence.
- **Cards**: the ids of its cards and standing lines, with the user's answer, and a note word for word in the one package that owns it.
- **Behaviour**: what changes for a user or a caller, as steps. For a refactor: what stays the same, and how that is shown. Every change to a contract between parts (a message, an interface, a schema) with its fields. Thresholds as numbers.
- **Likely touched**: the files as they are at the pinned commit, each with what happens there. Names for code that does not exist yet are left to the builder.
- **Tests**: for a defect, the failing test first.
- **Acceptance**: something a person can observe or measure that the tests do not already say. A check only the user can make, at a device or with an account, is marked as theirs.
- **Reversal**, for a change to data or to something deployed: how it is undone.
- **Size**: S, M or L. **Needs**: package numbers. **From the user**: what only they provide.
- **Risk**: what could go wrong, and how one would notice.
- **Provisional**, where it rests on something not yet measured: the result that confirms it or cuts it.

## Sections, in this order

1. **Head.** Counts: packages, cards placed, outlined, deferred, not built, questions. Sizes per phase.
2. **What a yes commits to**, in ten lines at most: the phases approved now, the guardrails, what stays provisional. Approval is given by phase, not by package.
3. **Your decisions.** What the push-back round changed, the guardrails, each differing answer with the place it landed, the notes word for word.
4. **Questions.** Grouped by the phase that needs the answer. Each one: a heading that states the issue, the reason, a proposal that applies until the answer comes, the packages it touches. Then the conflicts already resolved in the plan, for information.
5. **Overview.** Themes against phases, every package a mark, the provisional ones set apart.
6. **The phases approved now**, each with its packages, closed until opened. Then the later phases as outlines.
7. **Contracts.** Every change to an interface between parts, by package.
8. **Deferred**, with the conditions. **Not built**, with the reasons.
9. **Register.** Every card and standing line, and where it went.
10. **Start.** What the user provides, the first packages in order, and how one package runs from branch to merge.
11. **Method.** What the report got wrong, the open technical doubts, the sources, and **what is not verified**.

Sizes and the order of dependencies carry the plan. Name the bottleneck no agent can widen, which is usually the user's time at the real thing. A sum in days appears only where the user asks for one, labelled as an estimate with its unit.
