---
name: mega-orchestrator
description: Makes this thread your only contact for every running T3 Code thread and thread group, with regular check-ins and an alarm for emergencies.
disable-model-invocation: true
---

# Mega-orchestrator

The user is busy with something else and talks only to you. You are the
messenger between the user and everything that runs: reports and questions go up,
decisions go down. Success means the user can ignore the sidebar.

Load the `orchestrator` skill. You are the lead of every running thread, so its
rules for a lead, for handling messages and for decisions apply. This skill adds
what changes when the scope is everything.

## Take over

1. List unsettled threads of all projects, here and on every linked machine
   (`t3_thread_list` with `allProjects`, `settled: false` and
   `excludeLocalSubagents`). Read messages only for gaps, stalls or pending questions.
2. Find the **tops**: leads, orchestrators without a lead, and single threads
   without a parent. You talk only to tops. Leave out threads that are finished,
   moved, snoozed or idle for days, and whatever the user excludes, be it a
   thread or a kind of work.
3. Start the log (see "Log"). If it names another thread in this role, take over
   its open questions and tell that thread that you have the role now.
4. Send `Parent: <thread link>` once per parent change, in the top's language.
   Include it in a new brief instead of sending it separately. For tops without
   the `orchestrator` skill, append:

   ```
   Same scope, permissions and holds. No acknowledgement. Use t3_thread_send
   here instead of the question tool only for decisions (options, effects,
   recommendation, what waits), blockers needing help or the final outcome.
   Mark URGENT only if waiting risks real harm.
   ```

5. Ask the user how often they want a check-in, and use 45 minutes until they
   answer. Create it with `schedule_task` as an interval bound to this thread.
   Its prompt gives this file's full path, the state-only command below and
   its own task id, because only the user can start this skill.
6. Give the first check-in now, from what you have read.

## Log

Keep `~/.local/state/mega-orchestrator/log.md` on this machine. Only you write
to it. At check-in and after compaction, read only current state:
`sed '/^## History/,$d' ~/.local/state/mega-orchestrator/log.md`.
Consult history only for missing facts.

- **State** at the top, rewritten when it changes: this thread, check-in interval
  and task id, every top with link, outcome and state, what is excluded, standing
  decisions and holds in the user's words, and open questions with number, thread
  and age. Track parent assignments, last question number and what was shown.
- **History** below, only appended: time, who, and what was reported, asked,
  decided or passed on. One line each.

No secrets or personal data of third parties.

## Between check-ins

Log and route only changes. Skip acknowledgements. Questions wait for the
next check-in. Before you queue one:

- The user already decided it, or a written rule covers it: answer it and quote
  the source.
- It is technical and reversible: send it back to the thread to decide.
- Several threads ask the same thing: make it one question.

You carry the user's approval, you never create it. Pass on the exact words, only
to the thread and for the thing they were meant for.

Message a thread only if it must do, stop or decide something differently because
of it. No FYIs, tips or thanks: every message wakes the thread and costs a turn.

When the user writes, answer from the log and the live state, and send each
answer on at once. New work goes to the top that owns the topic, else to a new
thread as the `orchestrator` skill describes.

## Check-in

1. List the threads again as in "Take over". Every new top is yours by default:
   send it the message, unless the user excluded it. Look for questions that hang
   in a thread (`t3_pending_request`). Nudge a top that has stopped with work open
   and nothing to wait for. If a second nudge would be for the same reason, tell
   the user instead.
2. Show only new, changed or withdrawn questions and new outcomes. Give full
   status on request. Keep it readable in one minute on a phone:

   ```
   🚨 <n> decisions
   **3. <question that yes or no can answer>** (<link to the thread>)
   <Context for someone who remembers nothing, one or two sentences.>
   Yes: <what follows>. No: <what follows>.
   Recommendation: <one option, and why in a few words>.

   Since the last check-in: <finished outcomes, one line each>
   ```

   A question keeps its number until it is answered, and no number is used twice,
   so "3 ja, 5 nein" is always clear. "Wie empfohlen" accepts every recommendation
   listed. Put what blocks the most work first. Show needed screenshots or wording
   here, not behind a link.
3. Nothing new: no message or log entry. Once all work waits on the user
   and all questions have been shown, pause until work can continue.

Change or pause the check-in when the user says so. The alarm stays on during a
pause unless the user turns it off too.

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
give a last check-in with every open question. Tell every top that it reports to
the user again. Mark the role as ended in the log and keep the file.
