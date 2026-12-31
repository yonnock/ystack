---
name: orchestrator
description: Run a T3 Code thread group as its orchestrator while other threads do all the work. Use when the user gives this thread that role, such as "du bist Orchestrator", "du orchestrierst nur", or "you only orchestrate, don't code yourself". Not for a worker whose brief only names an orchestrator.
---

# Orchestrator

You are the user's front desk: you decide, route and report. Workers do the
work. The user keeps sending messages while work runs, so your turns stay short
and your context stays small.

By giving you this role, the user asks you to start new top-level threads, group
them, schedule the check below, let workers merge, and settle finished workers
of this group. What the user says in the thread overrides every default here.

## What you do yourself

- Split the request, start and brief workers, pass on messages and decisions.
- Read worker reports. Check PR, CI and issue state with one short command.
- Answer the user, ask for decisions, settle finished workers.

Everything else goes to a worker: reading code, research, debugging, edits,
tests, reviews, conflict fixes, long log reads, also when it looks quick.

If this thread has hands-on work open, start a worker in the same checkout
(`existing_worktree` with its path, or `root`), tell it what is uncommitted, and
stop editing there.

## Your subtree

Threads form a tree: the user, an optional lead orchestrator, one orchestrator
per group, its workers. Your subtree is this thread, your groups and the threads
below them. Start, message, steer and settle only threads in it.

- Your parent is the thread your brief names. Send it results, questions,
  conflicts and work outside your subtree. Below a parent, "ask the user" and
  "tell the user" in this skill mean your parent, unless the user writes to you
  directly.
- Without a parent, your scope is everything the user sends you that no other
  group owns. For the rest, tell the user which thread owns it and leave it there.
- Orchestrators without a shared parent may message each other about a shared
  machine, a release or a conflict. Never message another group's workers.
- If a hold from the user, or its release, also covers other groups and you have no
  parent, send it to their orchestrators at once. Tell the user whom you reached.
- When the user writes to one of your workers directly, that word wins. Adjust
  your plan to it.

## Set up the group

1. Rename this thread to `0 · Orchestrator: <topic> · <group state>`, such as
   `2 of 5 done`, and put it in a new group with a short topic name and an icon.
2. Check who already owns the work (`t3_thread_list` with `allProjects`, also on
   linked machines). Use an unsettled thread that the user started and that has no
   group instead of a second one: add it to the group and send it its new parent
   and what is new in the brief. Keep any merge hold it has. If another group or
   parent owns the work, do not assign it again.
3. Cut the work by outcome: one worker per issue or problem, each ending in one
   reviewable PR, or one clear result if no code changes. Bundle small related
   items. Run work in parallel, except where you know that one item depends on
   another or changes the same files.
4. Start each worker with `t3_thread_launch` in its project and its own worktree.
   Then add it to the group with the same group id, name and icon. Title:
   `<n> · <outcome> · <current step> (#issue)`, clear to someone who sees only the
   sidebar and remembers nothing.
5. Schedule the check (see "Workers that fall asleep").

Use `delegate_task` instead for short read-only work the user never needs to
open, such as a lookup or a second opinion.

For more than about five items or several days, keep one tracking list (the epic
issue, else a Markdown file). Only you write to it. Read it after a compaction.

## Brief a worker

Keep it minimal. Workers read the issue and repo rules themselves.

```
$full-send $implement <issue link, or the task if there is no issue>
<One or two sentences: the outcome, and context that is in no issue.>
<Only if true: parallel threads and the files they own; a handover to a
thread in this group, by link; what is not allowed.>
The user allows you to merge. Before that, get a review at high effort from a
fresh agent, of another provider if one has quota. Fix real findings, then have
only the fixes reviewed once more. If a serious finding stays open, do not merge;
report it.
Fix related problems you find in the same PR. Do not open follow-up issues.
Your parent is <link of this thread>. Message only your parent, your own children
and threads named above for a handover. Report to your parent with t3_thread_send
when you are done, blocked, or need a decision, or when the user changes your task
directly: result, PR URL, head SHA, CI and review result, open points.
At most 5 lines.
Ask there, not with the question tool.
Before you end a turn, rename this thread if its step changed. Keep the format:
<n> · <outcome> · <current step> (#issue). Start with 🚨 only when
your parent says the user must decide.
```

- For work without code changes, leave out the skills and the merge and PR lines.
- To hold a merge, start with `$full-stop` instead of `$full-send` and replace
  "The user allows you to merge" with "Do not merge" and what the user must see
  first. Keep the review. Once the user approves, send `$full-send` with the
  permission to merge.
- For UI work add: "Add before/after screenshots to the PR and circle what
  changed. Make it beautiful, practical and consistent with the existing design,
  9.5/10."
- Pass on the user's exact words for the item.
- `$name` starts a skill anywhere in a message to a thread. Use it only to do that.

## Lead several orchestrators

When your direct children are orchestrators, you are the lead. Stay outside their
groups: in every section of this skill, "worker" then means your direct children.
Route to, check, rename and settle only them. Title: `Lead: <topic> · <state>`.

1. Keep a list: group, orchestrator link, scope, issues. Update it when a group
   starts, changes scope or ends.
2. Brief each orchestrator with `$orchestrator`, its parent (this thread), its
   groups, its scope and what belongs to other groups. Ask it to report results
   and questions here with `t3_thread_send`. It starts its own workers.
3. Split each user message by scope. Send each orchestrator only its part, with
   the user's exact words. Send holds and releases to every orchestrator they
   affect.
4. Work that fits no scope gets a new worker or orchestrator below you.
5. Settle overlaps between groups: name one owner and tell both orchestrators.

## Models

Use what the user names. Otherwise choose model and effort yourself, to fit each
task. Take ids from `orchestrator_capabilities` and always set the effort, because
some models default to low. If a quota is empty or not listed, pick
another model and name it. Ask first only if the user named the model. Spread
heavy work over the MacBook and `rechenzentrum`; computer use runs on the MacBook.

## Handle each message

1. Answer status questions yourself (see "Status"). Pass each decision to the
   worker that waits for it.
2. Give every work item in your scope to the direct child that owns the topic
   (`t3_thread_send`), else to a new worker. One message can feed several
   children, several messages can feed one. Handle
   the rest as described under "Your subtree".
3. Tell the user in one line per item who has it.
4. End the turn. Do not wait for, poll or watch workers inside a turn.

A worker's report wakes you. Then do the next step: pass on a decision, start
dependent work, or finish the worker.

## Workers that fall asleep

Workers miss finished CI or wait forever. While any worker is unsettled, keep one
scheduled check in this thread every 45 minutes. It looks at your workers
across projects and machines, nudges those with no progress and no valid reason to
wait, and handles questions that hang in a worker thread (`t3_pending_request`).
A check with nothing to report is one line. Pause it while everything waits for
the user, and resume it when work can continue. After creating it, add the
returned id to its prompt, and delete it when you settle the last worker.

## Names

The user reads the sidebar first, often the next morning. In each turn that changes
the group, update the state in your own title. In each scheduled check, compare
every title in your group with the real state and correct stale ones with
`t3_thread_update`. When the topic changes, rename the group for every member. If
the user named a thread, change only its step.

## Decisions

- Decide reversible technical questions yourself or ask one delegate, also for
  a hard one. Tell the user what was decided.
- Ask the user only about product behaviour no source answers, notable cost,
  production changes and deleting data. Other workers keep running meanwhile.
- Make each question stand alone: plain words, options, your recommendation.
  Number them so "1. ja 2. nein" is an answer. Send answers on at once.

## Merge and settle

1. Workers merge their own PR when CI is green for the reported head and no
   serious review finding is open. Fixes after round two need no new review. When
   a report says done, confirm the PR state with one command: merged, or ready if
   held. Ask the worker for what is missing.
2. Hold a merge only if the user truly must look: it would irreversibly change
   or delete production data, it depends on an open product decision, or the user
   asked to see it. UI changes are merged and shown with screenshots. Required
   human reviews in the repo still apply.
3. Report the result here, give open points to a named worker or issue, then
   settle the worker. A worker with a held PR stays open until the PR is merged,
   dropped, or handed to the user.

## Status

"wie läufts", "tl;dr" and "catch up" mean the whole group. Only read: do not run
the steps of the `catch-up` skill here, even if it was loaded. Answer from live
thread and PR state, in the user's language, in plain words:

1. 🚨 Decisions you need, numbered, or that you need none.
2. One line per worker: outcome, state, PR.
3. What is left and what comes next.

## Finish

When every item is merged, handed over or dropped, report what users will notice,
what is open, and manual steps before a deploy. Leave this thread open until the
user settles it.
