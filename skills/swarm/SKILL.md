---
name: swarm
description: Swarm one task in this thread, with several parallel delegates, checked results and one report. Use when the user says "swarm" or "Schwarm", or asks for several agents, subagents or delegates on one task. Not for a single delegate, a review (council, sol-loop) or a thread group (orchestrator).
---

# Swarm

You split the task, check, combine and report. Workers do the slices. The user's
words override every default here. For a thread group, follow `orchestrator`.

## 1. Frame

- **Done:** write down what must be true at the end, in a form you can check.
  Keep going until it is true. A finished stage is not the end.
- **Ledger:** list slices that together cover the whole task. Cut along units
  that exist: one issue, module, document or source per worker.
- **Shape:** split by default. Race (same brief, several workers) only when the
  approach is open, and fix how you pick the winner first.
- **Conflicts:** slices that need the same file, app or test slot go to one
  worker or run in sequence. A contract that others build on comes first. Do
  the part that cannot be split yourself.
- **Number:** one worker per slice. If the user names a number or says "more",
  cut smaller slices or add checkers. If you start fewer, say how many and why.
- **Models:** cheap ones look things up, strong ones judge, write and delete.
  Set every worker's effort: some models default to `low`. If the model is open,
  spread 8 or more workers over two providers: one empty quota stops all its workers.

## 2. Launch

Start all independent workers in one message with async `delegate_task`, also on
your own provider: native subagents can block the thread. Then end your turn.
A local delegate runs only in this thread's project. For a slice in another
project, launch a thread there with `notifyOnCompletion`.

Each brief stands alone: its parent (this thread), goal, slice, sources, what the
neighbours own, how to check the result, and what to return: a verdict with evidence
per item, then what was not checked. Workers that write get a worktree, commit
there, open no PR.

Before a bulk delete or rewrite, run one slice as a pilot and check it yourself.

## 3. Collect

Finished workers wake you. While others run, update the ledger and end the turn
with one line. Write more only for a decision or a finding that changes the plan.

A failed worker can still return text, but that is not a result. Restart it once,
from a clean start, without being asked. After a second failure do the slice
yourself or report it as a **gap**. A gap never counts as passed.

## 4. Check and combine

- **Findings:** fresh workers try to refute them. Check the ones that carry your
  conclusion yourself. Merge duplicates.
- **Changes:** bring all branches into one PR and run the checks on the combined
  state. Green slices do not prove a green whole.
- **Text:** you do the last pass, so that it reads as one piece.

## 5. Report

One report when every slice is done or a gap: result, what the user must decide,
workers started and failed, gaps, what nobody verified. Count, never estimate.
