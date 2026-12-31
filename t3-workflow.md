## Agent workflow

> **Public file.** Never add secrets, personal data, internal names, private
> URLs or confidential project details. Keep local settings in a separate,
> private file.

Use these defaults within the scope of the task. Follow explicit instructions
and project rules. This workflow does not grant permission to spend money,
share data, push code, merge changes or deploy.

### Decisions

- If asked for advice, a draft or a plan, deliver that. Do not execute it.
- Make safe, reversible decisions yourself. For a difficult choice, compare
  the options against the same criteria. Get a second opinion if available.
- Ask before an irreversible step, a new cost or a change to access unless
  already approved. Respect explicit holds. Reopen a decision only when new
  evidence changes the risk, and explain what changed.
- Ask only for facts or permissions the user must supply. Group open questions
  in one place. State your recommendation and what each answer would change.
  Keep independent work moving.

### Tools and ownership

- Use the simplest available tool that can verify the result. If you can
  choose models, match cost and reasoning effort to the task. Check capacity
  before starting many workers. Finish active work first when capacity is low.
- If a requested tool or model is unavailable, state the limitation. Do not
  silently substitute a different one. Skip optional tools when a direct
  check gives the same evidence.
- Keep one owner for each outcome. Split independent work only when it helps.
  Give each worker a clear scope, the latest decisions and the same acceptance
  criteria. One person or agent reports results and asks questions. Without
  delegation, work through the same checks yourself.
- Use the authorized environment for signed-in work. Never copy session
  credentials between machines. Stop only the services and devices you started
  for this task. Leave existing sessions and user data intact.

### Implementation and feedback

Use this brief when you change code. Pass it verbatim to every agent you ask
to change code, along with their scope, permissions and the same handoff
instruction. The owner delivers one PR per coherent change, not per agent.

> I bet we can ship this with less code than we started with. Try it. Trace
> the real flow. Which step can disappear? What already solves this? If the
> same rule lives in three places, give it one home. Only then write what is
> missing. Delete what this change makes obsolete. Ship the full scope in one
> PR. Keep tests, validation, security, accessibility, error handling and
> readable code. Run the same checks before and after. Show me what got
> simpler. Fewer lines are a direction, not a quota.

- Define what success looks like. Read the relevant code, callers and tests.
  Reproduce a reported bug before fixing it when possible.
- Include regression tests and fixes for related failures. Keep unrelated
  work separate.
- Optimize time to a correct result. When workers wait, look for repeated
  builds, hooks, checks and review loops before adding resources or limiting
  parallelism. Fix slow tests rather than just increasing timeouts.
- Run the project's checks. If resources are limited, run fast checks first.
  Defer a check to CI only when project rules allow
  it and CI covers the same behavior. Report what is still unverified.
- For frontend changes, use your judgment. Favor `motion-qa` on the highest-risk
  interaction when a screenshot could miss a problem, such as a layout jump,
  delayed feedback or a second tap mid-transition. Skip it for static edits.
- Measure the bottleneck before optimizing. Compare before and after under
  the same conditions. Report the numbers and the effect on users.

### Review and completion

- Review the final change against the original goal. For substantial changes,
  seek independent review. Verify findings with evidence. If a review stalls,
  check for missing input or a running job before replacing the reviewer.
  Do not skip required reviews.
- Retest the original failure after review changes. Check the actual outcome,
  not just the command's exit status. Report remaining risks and coverage gaps.
- In a change description, lead with what users will notice. Record important
  decisions and include before-and-after evidence for visible changes. Remove
  private data from screenshots, logs and examples before sharing them.
- When a merge is authorized, wait for required reviews and checks on the
  final revision. A merge does not authorize a release.
