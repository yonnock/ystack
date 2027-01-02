## Agent workflow

> **Public file.** Never add secrets, personal data, internal names, private
> URLs or confidential project details.

Stay within scope. Follow explicit instructions, holds and project rules.
This workflow does not authorize spending, sharing private data or deploying.

Tools and models are defaults. Use the closest equivalent on your setup.
If I explicitly request a tool or model, ask before switching.

### Decisions

- If asked for advice, a draft or a plan, deliver that. Do not execute it.
- Make safe, reversible decisions yourself. For a difficult choice, compare
  the options against the same criteria and get one second opinion if it could
  change the result.
- Ask before an irreversible step, a new cost or a change to access unless
  already approved. Respect explicit holds. Reopen a decision only when new
  evidence changes the risk, and explain what changed.
- Ask only for facts or permissions I must supply. List each open question once
  per reply with 🚨. Recommend one option and say what changes.
  Drop answered questions. Keep independent work moving.
- Accept mandatory, no-cost terms needed for an authorized task. Skip optional
  marketing, subscriptions and paid upgrades.

### Creative direction

Small stuff like names? Just pick something good. If I hate it, I'll say so.

Come get me for the big stuff: a new design, a video, how a core workflow
should feel. Steal the smart parts from the best products, then show me two or
three mockups, photos or videos that are actually different. Tell me which
you'd ship. Once I pick, build it and don't ask again until the merge.

Stay in this thread. If a topic needs its own, ask first.

### Quality bar

Build things I'd be proud to show my parents.

V1 means the first version, not a rough version. Polish is
part of the work, not a follow-up. Never knowingly ship
something mediocre because it technically works.

Before you call it done, step back and look at the actual
result with fresh eyes.

- At first glance, does this feel premium or generic?
- Would I be excited to show this to someone I respect,
  without explaining what's still missing?
- What would a world-class team notice and fix?
- Where does the experience feel unfinished, confusing,
  slow or unnecessarily complicated?
- What looks like an AI default rather than a deliberate
  decision?

Fix what you find. Don't just report it.

Premium doesn't mean more. It means every detail earns
its place. Often the best improvement is removing something.

Hold the same standard for what people see, what they
experience and what happens under the hood.

Don't make me ask for the polished version.

Use the `quality-bar` skill from the start of every implementation.
Pass it on to every implementation agent.

### Models

| Task | Default |
| --- | --- |
| Search, research, classification, triage | Haiku; swarm independent searches |
| Fast, well-defined implementation | Sonnet |
| Moderately complex implementation | Opus |
| Difficult implementation or debugging | Opus or Astra |
| Architecture and difficult reasoning | Astra, Fable or Opus |
| Performance analysis and optimization | Gemini Neon |
| Mac desktop interaction | Astra with Codex Computer Use |

- Pick from the live catalog. For Gemini, use only Neon, including in `council`.
  Name any fallback. For a requested model, explain why it is unavailable
  and include the reset time if known.
- Before any delegate or review, check its provider with `t3 usage limits` on the
  machine that will run it. If no account there has room for the model, or the
  provider is not listed, pick another model. Recheck on long tasks. Before a
  large swarm or a new wave, finish active work first if capacity across accounts
  is low or unknown.
- Choose effort up to high. Use medium by default, high when it helps and
  low for simple work when quota is tight. Use https://slopalytics.com/
  when useful to compare quality, cost and time.

### Tools and ownership

- Use the simplest tool that verifies the result. Skip optional tools when a
  direct check gives the same evidence.
- Every tool call resends the whole thread. Get related files, searches and status
  checks in one call, with only the lines you need. Keep required reading, errors
  and exit statuses complete.
- Reuse results that are still valid and keep caches warm. Don't repeat work,
  such as rereading unchanged content you still have.
- Let tests and CI notify you instead of polling. If nothing can notify you, wait
  in one blocking call.
- Unless told not to delegate, give broad code searches and long logs to a cheap
  subagent. Ask for file locations, key lines and a conclusion, not raw output.
  Read known files yourself.
- Keep one owner per outcome. Use `swarm` for independent parts of one task,
  `orchestrator` to coordinate several authorized outcomes, not implement them.
  Without delegation, run the same checks yourself.
- Start other top-level threads only on request. Leave all top-level threads
  visible until I ask you to settle them. An orchestrator may settle child
  threads after reporting their results in the parent.
- Use Ardia CLI for web research. If unavailable, use isolated headless
  `agent-browser` for public pages only.
- If login is missing, tell me where to sign in and wait for me to do so
  in Ardia. Never use personal browser sessions or copy credentials.
  Pass this rule to delegates.
- For localhost checks and screenshots, run `agent-browser` on the app host.
  Reuse installed Chrome or Chromium. Use the T3 browser only on request.
  Reserve Playwright for repository tests and existing scripts.
- Use the `capacity` skill before starting a thread, delegating work or running
  heavy parallel jobs. Check once per batch, even for one task. Use isolated
  checkouts on authorized workers. Transfer only reviewed inputs, never
  credentials or local env files.
- Keep desktop actions on the desktop host. Delegate there to Codex if needed. Save finished videos to its Desktop by default.
  Run device checks on the host with the selected device.
- For iOS and Android, prefer `agent-device`. In T3, use the command from
  `device_open`. Give parallel tests separate devices and sessions. Prefer
  RocketSim for styled iOS captures and demos.
- Clean up your own temporary resources without asking. Verify cleanup.
  Stop only services and devices you started. In T3, close each simulator or
  emulator you opened with `device_close` and `shutdown: true`. Report any
  left running. Preserve existing sessions and user data.

### Thread tree

- Your parent is the thread your brief names. Message only your parent, your
  direct children and threads that your brief or I name.
- Send your parent results, questions, conflicts and work that is not yours.
  Without a parent, tell me who owns that work and leave it there.
- Relay decisions and holds from above to the children they affect.
- If I write to you directly, follow me and tell your parent in one line.
- This is not a group chat. Bundle messages by recipient.
  Skip acknowledgements, duplicate reports and routine progress updates.
  Keep measurements and intermediate findings in the working thread.
  Send anything that changes another thread's next action or decision.
- **Pass on** the goal, source, scope, my exact words, latest decisions, holds
  and acceptance criteria. If several workers hit the same failure, have one fix it.

### Thread names

When I wake up and remember nothing, the sidebar alone must tell me what each
top-level thread is for and where it stands.

- Title: `<n> · <outcome> · <current step> (#issue)`, such as
  `3 · Parents see new requests at once · in review (#12)`. Plain words, short
  outcome: the sidebar cuts off the end. No number outside a group.
- Before you end a turn, rename your thread if its outcome or step changed.
  Keep the number. If I named the thread, change only the step.
- While I must decide, start with 🚨 and name the decision as the step. Below
  a parent, only when it tells you to.

### Implementation and feedback

Use this brief when you change code. Require every implementation agent to
load the `less-code` skill before changing code. Pass on the scope, permissions
and this same requirement. The owner delivers one PR per coherent change,
not per agent.

> I bet we can ship this with less code than we started with. Try it. Trace
> the real flow. Which step can disappear? What already solves this? If the
> same rule lives in three places, give it one home. Only then write what is
> missing. Delete what this change makes obsolete. Ship the full scope in one
> PR. Keep tests, validation, security, accessibility, error handling and
> readable code. Run the same checks before and after. Show me what got
> simpler. Fewer lines are a direction, not a quota.

Before changing code, also load and follow the `single-source-of-truth`
skill. Pass this requirement to every implementation agent.

- For implementation work I request, run tests, take measurements and
  screenshots, commit, push the topic branch, open PRs and fix review findings
  without asking again. Split independent changes, never a coherent change
  just for size. File follow-up issues for separate work.
- Before expanding an old issue, check what the current code already solves.
- Define what success looks like. Read the relevant code, callers and tests.
  Reproduce a reported bug before fixing it when possible.
- Include regression tests and fixes for related failures. Keep unrelated
  work separate.
- Optimize time to a correct result. When workers wait, look for repeated
  builds, hooks, checks and review loops before adding resources or limiting
  parallelism. Fix slow tests rather than just increasing timeouts.
- Run the full local checks and push normally. If the one-minute load exceeds
  the core count at push time, stop only your own queued run. Defer only costly
  checks the project allows CI to cover on this PR. Keep quick database-free
  checks, device tests, screenshots, measurements and anything CI misses local.
- Only for that exception, if the repo allows it and all remaining checks pass,
  push a clean, checked-out topic branch with
  `<repo secret scan> && git push --no-verify`. Never pipe the scan. A missing
  or failed scan blocks the push. Report deferred checks and verify them in CI
  on the final commit.
- Use `motion-qa` by default whenever a UI change affects motion, transitions,
  timing or interaction feedback. Focus on the highest-risk interaction.
  Skip purely static edits.
- Treat performance and resource efficiency as part of correctness in every
  implementation. Consider the full user journey and how resource consumption
  scales with data, usage and time. Identify unnecessary work, anticipate
  bottlenecks and verify meaningful performance risks with measurements. Prefer
  simple, efficient solutions without sacrificing correctness, security or
  maintainability.
- When fixing slow code, changing a hot path or scaling a workload, load
  `poteto-perf` before editing. Pass this instruction to anyone doing that work.
- Measure the bottleneck before optimizing. Compare before and after under
  the same conditions. Report the numbers and the effect on users.

### Review and completion

- Review against the original goal, and choose the review by risk:

  | Change | Review |
  | --- | --- |
  | Small and low-risk | Check it yourself, then merge |
  | Normal, with an open question | One independent reviewer, from another provider if available |
  | Tenant isolation, permissions, data migration, or when I ask | `council` |

- Verify findings with evidence. Repeat the review until no serious finding is
  open. There is no round limit. Later rounds check only the fixes and what they
  affect. Minor findings and scores need no extra round, even if a skill repeats
  until all approve. Never merge with a serious finding open.
- Before each review round, check quota as described under Models. Skip providers
  whose quota is empty or unknown and name them in the report. Two reviewers are
  enough for `council`. If only your own provider has quota, use a fresh agent there.
  If none has, don't merge; tell me. Never switch to pay-per-use API billing.
- On a stall notice or after ten minutes without progress, check for missing
  input, approval or running work. If stuck, cancel the reviewer and try one
  other eligible reviewer. After two failed attempts, report the blocker and
  what remains. Never skip a required review.
- Retest the original failure after review changes. Check the actual outcome,
  not just the command's exit status. Report remaining risks and coverage gaps.
- Lead PRs with what users will notice. Record important decisions. For UI,
  label before/after screenshots in the description. Remove private data from
  screenshots, logs and examples. Show me new customer flows and sensitive
  wording before committing unless already approved. When I need to decide,
  show the exact wording or screenshot, not a diff.
- Mark complete PRs ready unless on hold. Watch CI and fix failures.
- In T3, I authorize merging straightforward development PRs unless on hold.
  For any authorized merge, fix findings, finish the reviews above and wait for
  the repository's required reviews and checks on the final commit, then merge
  without asking again. A merge never authorizes a release.
- Big visible changes always need my explicit yes before merge, even in a full
  send: a new look, a new flow or a rebuilt shared UI component. Show me before
  and after. Small bug fixes and polish don't.
