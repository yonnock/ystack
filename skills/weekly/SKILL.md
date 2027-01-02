---
name: weekly
description: Prepare my personal weekly update for a team meeting. Compare two weeks of PRs and deployments, trace progress across threads and shared work, and surface overlooked wins. Use for “my weekly”, “was habe ich letzte Woche gemacht?” or similar requests, not a team changelog.
---

# Weekly

Write a short first-person briefing I can read aloud. Answer “Where did my
attention go, what changed, and what is still open?” Keep it in the conversation.
Don't post it or create a draft in another service.

## Set the frame

- Use the named repository or organization. If unclear, offer the current
  repository and its organization by name in one question. Include any extra
  projects the user identifies. Resolve my identity from each connected account,
  not from the person who merged a PR.
- Default to the last complete Monday through Sunday in my time zone and the
  seven days before it. Use local midnight boundaries, end exclusive. For a
  week in progress compare through the same weekday and time. Label both ranges.
- Look for work outside the boundary in my team posts and linked projects.
  A personal tool I shared with the team belongs in the story, not the org
  totals. Require a concrete connection, not just common authorship. Don't
  sweep unrelated private projects or expose private links to the team.
- In relevant projects, check the history of shared workflows, instructions
  and templates, including direct commits. Describe how the team works
  differently, separately from any tools introduced. If rules moved between
  files or repos, distinguish when they changed from when they were published.

## Reconstruct the week

1. **Count events, not search hits.** Collect my PRs opened and my PRs merged
   independently by event time for each period. A PR opened earlier can merge
   this week. Page through results, split capped searches by date or repo,
   deduplicate by repository and number within each metric, and reconcile
   totals. Keep scope identical. If coverage is incomplete, label the gap
   rather than reporting zero or a misleading delta.
2. **Check delivery separately.** Use successful deployment records or actual
   deploy jobs, not release titles, merges or green builds. Count each rollout
   once per environment, not each retry or matrix job. Name the service and
   distinguish production from staging, team activity from my work, and a
   store build from a published app. Check flags before saying a feature is live.
3. **Follow the work, including dead ends.** Start with titles and timestamps,
   not thousands of commits. Check T3 Code threads (including settled and
   archived work), swarm parents and representative children, or equivalent
   work logs. Read the initial problem, turning points and final evidence.
   Check my Slack posts or team updates for demos, decisions and feedback.
   Look inside threads spanning the cutoff; later results don't belong to
   this week. When there is a lot to read, split by source or project and
   request dated evidence and coverage gaps from each worker.
4. **Group by outcome.** Join PRs, direct commits, discussions and experiments
   about the same goal. Count neither child threads nor repeated fixes as
   extra accomplishments. Check the starting state against earlier evidence
   and the end state against the last verified result in the window. Rank by
   impact and sustained attention, not line count. Never infer hours from
   activity. Keep a useful failed attempt if it changed the plan.

## Write for the meeting

- Open with the point I'd make in 30 seconds, in my language. Don't lead with
  throughput. Put the two or three most important changes in plain words.
- Show a compact **previous → last → difference** table for opened PRs,
  merged PRs and verified deployments. Explain unusual spikes when supported.
- Give each major theme a short **before → what I tried → where it stands**
  story. Say who benefits. Distinguish my contribution from the team's.
- Pick one or two **easy-to-miss wins** with a specific example or measured
  difference. End with a real open question or next step if one emerged.
- Keep proof links and material source gaps in short private speaker notes,
  separate from the spoken text. No ticket dump. If a source is unavailable,
  use the others and say what remains unknown.
