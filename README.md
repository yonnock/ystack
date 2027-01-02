# ystack

The agent skills I wrote and use every day. They work with Claude Code, Codex and
any other agent that reads the [Agent Skills](https://agentskills.io) format.

## Install

```console
npx skills add yonnock/ystack --global --skill '*'
```

Pick single skills with `--skill unknown-unknowns test-audit`, or list them first
with `npx skills add yonnock/ystack --list`. Update later with
`npx skills update --global`.

## Agent workflow

[Read my T3 Code workflow](t3-workflow.md), from model selection and creative
decisions to review and merge. It's plain Markdown. Use the parts that fit
your setup and swap in your own tools and models.

The [full installer](#the-rest-of-my-stack) includes `council` via
[tstack](https://github.com/t3dotgg/tstack), plus `swarm` and `orchestrator`
from ystack. Neither installer changes your instructions.

1. Review the permissions first. Agents can push requested work to a topic
   branch and open PRs. In T3 they can also merge straightforward development PRs
   after review and checks. Remove permissions you want to grant case by case.
2. Copy the sections you want into `AGENTS.md`, `CLAUDE.md` or custom instructions.
   Keep project commands in that project's instructions.
3. To update, compare with the current version. Remove copied sections to opt out.

### My two-machine setup (optional)

I use a MacBook for desktop work and a Linux worker called `rechenzentrum`.
On one machine, skip pairing and run `t3 usage limits` locally.

1. Install [T3 Code](https://github.com/pingdotgg/t3code) and sign in to your
   providers on each machine. Run `t3 up` on the worker to set up remote access.
2. Run `t3 pair` on the worker. On the MacBook, run `t3 environment link --from -`.
   Paste the worker URL and pairing code on one line, separated by a space.
   Press Enter, then Ctrl-D. The code expires after five minutes by default.
   The link requires approval by default. Keep the code out of chat.
3. Check `t3 environment list` on the MacBook and `t3 usage limits` on each
   machine. Limits are cached. Name your machines and their roles in your own
   instructions; the workflow only says "desktop host" and "worker".

**This repository is public.** Do not contribute secrets, personal data,
internal names, private URLs or confidential examples.

## Skills

### Thinking

| Skill | What it does |
| --- | --- |
| `unknown-unknowns` | Finds surprising blind spots that would change a decision, with evidence |
| `extrapolate-knowledge` | Connects what you know into a larger model, what could disprove it and what follows |
| `double-check-fact-check` | Verifies claims against primary sources and empirical checks |

### Engineering

| Skill | What it does |
| --- | --- |
| `quality-bar` | Checks the first impression, the full experience and the work under the hood before handoff |
| `less-code` | Finds steps to remove and code to reuse before implementing a change |
| `single-source-of-truth` | Finds where each rule belongs so one change reaches all affected callers |
| [`poteto-perf`](skills/poteto-perf/SKILL.md) | Applies [Lauren’s two prompts](https://x.com/poteto/status/2139142978375463208) to a known bottleneck or hot path |
| `test-audit` | Finds and removes low-value, duplicative or implementation-coupled tests |
| `pr-merge-prompt` | Turns a list of pull requests into a prompt for a sequential review and merge loop |
| `hill-climb-prompt-maker` | Writes optimization-loop prompts with baselines, verifiers and stopping rules |
| `nh-overhaul` | Prepares a large change in three stages, each one HTML page: a verified report from parallel analyses, a deck of decision cards, and a plan of work packages for approval |
| `creating-team-skills` | Turns a non-obvious solution into a reusable skill for the team |
| `gitguardian` | Checks GitGuardian results on a pull request and investigates secret alerts |
| `pr-screenshots` | Uploads screenshots to a GitHub pull request or issue as native attachments (in German) |

### Performance prompts from X

Use [`poteto-perf`](skills/poteto-perf/SKILL.md) for a specific change.
For a wider search, pick a starting point below. These are verbatim excerpts,
not instructions to run every hunt.

| When | Prompt | Source |
| --- | --- | --- |
| Finding a runtime bottleneck | “My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.” | [Theo](https://x.com/theo/status/2136193758953976207) · [`theo-speed-up-app`](skills/theo-speed-up-app/SKILL.md) |
| Testing a proposed win | “Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.” | [Theo](https://x.com/theo/status/2136193758953976207) |
| Waiting on tools | “How much time is spent waiting on things? What things can we speed up by 10x?” | [Theo](https://x.com/theo/status/2136193757372686745) · [`theo-speed-up-tool-calls`](skills/theo-speed-up-tool-calls/SKILL.md) |
| Reducing compute | “How can we optimize our codebase and our workflows to use less compute?” | [Theo](https://x.com/theo/status/2136193755938222190) · [`theo-reduce-agent-cpu-and-ram`](skills/theo-reduce-agent-cpu-and-ram/SKILL.md) |
| Minimal prompt | “make it faster” | [Peter Steinberger](https://x.com/steipete/status/1974026420276851141) |

### Theo prompts

Use `theo-write-hunt-prompt` to turn a goal or even a vague complaint into a
copyable T3 prompt. It writes a bold bet, two follow-ups for stalled hunts and
a rule for new ones after that, so the hunt runs until you stop it or your
budget runs out. It does not start the hunt. For example: “The app feels slow
even when the pages load quickly.”

Adapted from [Theo's](https://x.com/theo) coding agent prompts. The five hunts
use [T3 Code](https://github.com/pingdotgg/t3code) to keep looking for wins
while separate agents implement and measure each confirmed improvement.

| Skill | What it does |
| --- | --- |
| `theo-speed-up-app` | Hunts for runtime wins under real and adverse conditions |
| `theo-simplify-code` | Hunts for simpler ways to deliver the same behavior across whole features |
| `theo-remove-ai-slop` | Hunts for generated clutter and checks whether each removal is safe |
| `theo-trim-test-suite` | Hunts for redundant and flaky tests while protecting regression coverage |
| `theo-reduce-agent-cpu-and-ram` | Hunts for CPU and memory bottlenecks in agent workflows |
| `theo-speed-up-tool-calls` | Finds slow tool calls in session history and ranks potential time savings |
| `theo-speed-up-ci` | Ranks CI improvements by runtime, cost and risk |
| `theo-build-evals-from-failures` | Turns recurring agent failures into reproducible evaluations with Claude Code |

### Agent teams

These need [T3 Code](https://github.com/pingdotgg/t3code). `orchestrator` also uses
`full-send`, `full-stop` and `implement`, which `install.sh` installs.

| Skill | What it does |
| --- | --- |
| [`capacity`](skills/capacity/SKILL.md) | Compare linked machines before spawning work. Includes terminal setup and troubleshooting for `ystack capacity`. |
| `swarm` | Splits one task over several parallel agents, checks their results and writes one report |
| `orchestrator` | Turns a thread into the orchestrator of a thread group, or the lead of several: it splits, routes and reports while other threads do the work |
| [`bug-hq`](skills/bug-hq/SKILL.md) | Suggests bugs or starts an approved batch with one issue link and matching skills per worker. Uses `orchestrator` to run the group. |
| `mega-orchestrator` | Makes a thread your only contact for everything that runs: it collects questions from all thread groups, checks in at your interval and rings an alarm on your Mac in an emergency |

### Frontend

| Skill | What it does |
| --- | --- |
| `mobbin-research` | Uses Ardia to compare real apps, sites, flows and motion on Mobbin before making design decisions |
| `motion-qa` | Replays UI workflows with seeded pacing and isolates short transitions in timestamped filmstrips |
| `responsive-screenshots` | Screenshots every view at six device sizes and reports horizontal overflow |
| `ui-before-after-generic` | Captures verified before/after screenshot pairs of a UI change |
| `optimizing-form-accessibility` | Improves keyboard navigation and focus handling in forms |
| `canvas-animation` | Builds interactive canvas animations for React and Next.js sites |

### Writing

| Skill | What it does |
| --- | --- |
| `orwell-writing-rules` | Applies Orwell's rules to prose, docs, comments and commit messages |

### Productivity

| Skill | What it does |
| --- | --- |
| `inbox-zero` | Triages every email inbox down to the open threads, filing the rest where your own folders show it belongs |

### macOS

These read local app data and need macOS.

| Skill | What it does |
| --- | --- |
| `apple-mail-client` | Searches, reads, drafts and organizes mail in Apple Mail |
| `imessage` | Searches and sends iMessages and SMS |
| `whatsapp-search` | Searches the local WhatsApp message history |
| `audio-transcriber` | Transcribes audio files and voice notes locally with Whisper |
| `clipboard-copy` | Copies text to the system clipboard |
| `disk-cleanup` | Frees disk space by trimming the Go build cache and the npm cache |

## The rest of my stack

`install.sh` installs ystack plus the third-party skills I use, for Claude Code
and Codex:

```console
curl -fsSL https://raw.githubusercontent.com/yonnock/ystack/main/install.sh | bash
```

| Source | Skills |
| --- | --- |
| [t3dotgg/tstack](https://github.com/t3dotgg/tstack) | all |
| [mattpocock/skills](https://github.com/mattpocock/skills) | all |
| [yonnock/wt](https://github.com/yonnock/wt) | `wt` |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | `find-skills` |
| [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | `agent-desktop` |
| [yetone/kill-ai-slop](https://github.com/yetone/kill-ai-slop) | `kill-ai-slop` |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `security-audit` |
| [latent-spaces/brag](https://github.com/latent-spaces/brag) | `brag`, `brag-slim` |
| [caldoai/skills](https://github.com/caldoai/skills) | `untangle-codebase` |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | `agent-browser` |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `vercel-react-best-practices`, `web-design-guidelines` |
| [upstash/context7](https://github.com/upstash/context7) | `find-docs` |
| [blader/humanizer](https://github.com/blader/humanizer) | `humanizer` |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail` |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | `i-have-adhd` |

Run the same command again to bring everything up to date. Third-party skills are
installed from their own repositories at their current version. Review them before
use. `./install.sh --own-only` skips them. `ponytail` and `i-have-adhd` change how
an agent works and answers in general; remove them with `npx skills remove` if you
do not want that.

## Development

Edit skills in a checkout and link them into the agent directory, so changes are
live and land in Git:

```console
git clone git@github.com:yonnock/ystack.git
ln -s "$PWD/ystack/skills/test-audit" ~/.claude/skills/test-audit
```

## License

[MIT](LICENSE)
