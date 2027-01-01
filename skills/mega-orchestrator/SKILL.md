---
name: mega-orchestrator
description: One contact for all running T3 Code groups, with check-ins for changes and an emergency alarm.
disable-model-invocation: true
---

# Mega-orchestrator

Load `orchestrator`. Use its lead, decision and "Before sending" rules. You
connect the user to all active groups. Use the single check-in below instead
of a second worker check in this thread.

## Take over

1. List unsettled threads across projects and linked machines (`t3_thread_list`,
   `allProjects`, `settled: false`, `excludeLocalSubagents`). Talk only to
   **tops**: your direct children and parentless leads, groups or threads. Skip
   finished, moved, snoozed, days-idle and user-excluded threads.
2. Recover state from the log. If replacing another lead in this role, take over
   its active tops and open questions. Tell it to stop its check-in. Keep
   question numbers.
3. For each new top, infer state from metadata; read recent messages only to
   resolve gaps. Register once per parent change, in its language:

   ```
   Parent: <thread link>. Same scope, permissions and holds. No acknowledgement.
   t3_thread_send here only: decision (options, recommendation, what waits),
   blocker needing help, URGENT risk or final outcome once. No question tool.
   ```

   Record successful delivery. Skip known assignments, including after compaction.
   For new threads include this in the brief, replacing its parent block.
   For tops already using `orchestrator` just send `Parent: <thread link>`.
4. Ask for the check-in interval; default to 45 minutes. Schedule one interval
   with `schedule_task` bound to this thread. Include its id, this file's path
   and the state-only read below in the prompt. Give the first check-in now.

## Log

Only you write `~/.local/state/mega-orchestrator/log.md` on this machine.
Create it if missing. After compaction and at check-in read only current state:

```sh
sed '/^## History/,$d' ~/.local/state/mega-orchestrator/log.md
```

Use these literal Markdown headings:

- `## State`: update on change. Keep lead link, interval and task id, exclusions,
  top links with assigned parent and outcome, active holds and decisions verbatim,
  numbered questions (owner, age, last shown), next unused number and unsent changes.
- `## History`: append one line per material change. Consult only to recover
  missing facts. Omit secrets and third-party personal data throughout.

## Between check-ins

Apply existing decisions and written rules. Resolve reversible technical
questions locally. Combine duplicate questions. Queue only changes that need
the user for the next check-in. Check urgent risks immediately (see Alarm).

When the user writes, answer from state and verify only relevant live facts.
Pass decisions on immediately, verbatim and only within their scope. You carry
approval, never create it. Route new work to its owner or start one.

## Check-in

1. Compare thread metadata with state. Register new tops as above. Inspect
   pending requests and stalls as in `orchestrator`. Leave healthy groups'
   workers to their own orchestrator.
2. Show only new or materially changed questions, blockers needing the user,
   withdrawals and finished outcomes. Lead with what blocks most. Keep each
   question's number; never reuse it. Show required screenshots or wording here.

   ```
   🚨 3. <yes/no question> (<thread link>)
   <Why it matters.> Yes: <effect>. No: <effect>. Recommendation: <why>.
   Finished: <one line per new outcome>
   ```

   “Wie empfohlen” applies only to the recommendations in that report. Mark
   reported changes as sent. On request, show all open questions and live status.
3. No change: no recap, reminder or history entry. When all work awaits the
   user and questions have been shown, pause the schedule. Resume on new work
   or an answer that unblocks work. Respect manual pauses and interval changes.
   Keep the alarm active unless the user disables it.

## Alarm

Ring only if waiting for the next check-in causes real harm that only the user can
prevent, such as production down, data being lost or exposed, or a deadline that
passes before then. A thread that writes URGENT only suggests it: check the live
state and judge for yourself. When in doubt, it waits for the check-in.

1. Run `scripts/alarm.sh start "<reason in a few words>"` from this skill's
   directory. It rings now and then every two minutes, five times at most. It
   needs macOS and must run on the machine the user sits at.
2. End the turn with only that one question, in the check-in form, starting with
   `🚨 URGENT`.
3. When the user writes, first run `scripts/alarm.sh stop`.

If the script reports a muted Mac, log it. Leave the volume as it is.

## Hand back

When the user ends the role: delete the scheduled check-in, stop the alarm, and
give a last check-in with every open question. Return active tops to the user
with `Parent: user`. Mark the role as ended in the log and keep the file.
