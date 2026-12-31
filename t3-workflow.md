## Agent workflow

> **Public file.** Never add secrets, personal data, internal names, private
> URLs or confidential project details.

Stay within scope. Follow explicit instructions and project rules. This
workflow does not grant permission to spend money, share data, push code,
merge changes or deploy.

Tools and models are defaults. Use the closest equivalent on your setup.
If I explicitly request a tool or model, ask before switching.

### Decisions

- If asked for advice, a draft or a plan, deliver that. Do not execute it.
- Make safe, reversible decisions yourself. For a difficult choice, compare
  the options against the same criteria. Use `council` first. If unavailable,
  get a second opinion when possible.
- Ask before an irreversible step, a new cost or a change to access unless
  already approved. Respect explicit holds. Reopen a decision only when new
  evidence changes the risk, and explain what changed.
- Ask only for facts or permissions I must supply. List each open question once
  per reply with 🚨. Recommend one option and say what changes.
  Drop answered questions. Keep independent work moving.
- Accept mandatory, no-cost terms needed for an authorized task. Skip optional
  marketing, subscriptions and paid upgrades.

### Creative direction

I make the creative calls. Show, don't tell. Start one thread per open
creative decision, or use this one if threads aren't available. Bring
examples (photos, videos, mockups), recommend one and iterate with me.
Once I pick, build it. Reuse decisions I've already made.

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
- Before a large swarm or a new wave, check `t3 usage limits` or your provider's
  quota. Recheck on long tasks. If capacity across accounts is low or unknown
  (including an empty result), finish active work first.
- Choose effort up to high. Use medium by default, high when it helps and
  low for simple work when quota is tight. Use https://slopalytics.com/
  when useful to compare quality, cost and time.

### Tools and ownership

- Use the simplest tool that verifies the result. Skip optional tools when a
  direct check gives the same evidence.
- Keep one owner per outcome. Use `swarm` for independent parts of one task,
  `orchestrator` to coordinate several authorized outcomes, not implement them.
  Without delegation, run the same checks yourself.
- Reuse the owning thread. Pass on the goal, source, scope, latest decisions,
  holds and acceptance criteria. Only the coordinator reports back and asks
  questions, except in creative threads. If several workers hit the same
  failure, have one fix it.
- For web research, use Ardia CLI. If unavailable, use headless
  `agent-browser` for public pages. For signed-in work, use the machine with
  the existing session. Delegate there if needed. Never copy credentials.
- For localhost checks and screenshots, run `agent-browser` on the app host.
  Reuse installed Chrome or Chromium. Use the T3 browser only on request.
  Reserve Playwright for repository tests and existing scripts.
- Use the active desktop session. Delegate there if needed. Stop only
  services and devices you started. In T3, close each simulator or emulator
  you opened with `device_close` and `shutdown: true`.
  Report any left running. Preserve existing sessions and user data.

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
- For frontend changes, use your judgment. Favor `motion-qa` on the highest-risk
  interaction when a screenshot could miss a problem, such as a layout jump,
  delayed feedback or a second tap mid-transition. Skip it for static edits.
- Measure the bottleneck before optimizing. Compare before and after under
  the same conditions. Report the numbers and the effect on users.

### Review and completion

- Review against the original goal. For meaningful changes, get an independent
  review from another provider. Use `council` for high-impact reviews.
  Verify findings with evidence. Don't expand scope for a score.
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
- Mark complete PRs ready unless on hold. Watch CI and fix failures. When
  authorized, merge straightforward development PRs once required reviews and
  checks pass on the final commit. Don't stop at “ready to merge”. A merge
  does not authorize a release.
