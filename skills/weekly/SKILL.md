---
name: weekly
description: Prepare my personal weekly update for a team meeting. Compare two weeks of PRs and deployments, trace progress across threads and shared work, and surface overlooked wins. Use for “my weekly”, “was habe ich letzte Woche gemacht?” or similar requests, not a team changelog.
---

# Weekly

Give me cues to speak from, not a script. Answer “Where did my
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
   work logs. Inventory thread group names first. Use them as candidate
   themes, then check the initial problem, turning points and final evidence.
   A group marked complete may still have an unreleased feature.
   Check my Slack posts or team updates for demos, decisions and feedback.
   Look inside threads spanning the cutoff; later results don't belong to
   this week. When there is a lot to read, split by source or project and
   request dated evidence and coverage gaps from each worker.
4. **Group by outcome.** Join PRs, direct commits, discussions and experiments
   about the same goal. Start with the priorities I named, not the biggest
   PR counts. Check for cross-cutting work hidden by feature titles: cleanup,
   performance, tooling, CI and operations. Keep only supported themes.
   Count neither child threads nor repeated fixes as
   extra accomplishments. Check the starting state against earlier evidence
   and the end state against the last verified result in the window. Rank by
   impact and sustained attention, not line count. Never infer hours from
   activity. Keep a useful failed attempt if it changed the plan.

## Write for the meeting

- In my language, offer a 30-second opener on the main change. That's the
  only prose. The rest should fit a glance while talking.
- Put the main project first and give it the most room. Use recognizable
  group names where helpful, merging related groups under one heading.
  Give each theme a few short bullets, one concrete talking point per line:
  a new capability, a before → after measurement, a decision or a loose end.
  Use my vocabulary. Distinguish my work from the team's.
- Weave small wins and useful failed experiments into their themes. Don't
  invent a discussion question or end every section with a status report.
- Put a compact **previous → current → difference** table after the themes.
  Keep proof links, scope and material gaps in private notes. If my examples
  cross the cutoff, label the later work separately or show a second period
  with its own comparison. Never silently mix weeks.
