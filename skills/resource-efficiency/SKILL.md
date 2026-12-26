---
name: resource-efficiency
description: Keep work fast and resource-light on modest hardware. Use on any dev task (writing, reviewing, or refactoring code, running shell commands, builds, tests, searches, tool calls, subagents) and whenever choosing between approaches with different CPU, memory, disk, network, or token cost.
---

# Resource efficiency

Assume the code and commands also run on old laptops, small CI runners, and
slow networks. Pick the cheapest approach that fully meets the requirement.
Correctness, security, and clarity still come first; spend resources when the
task needs them, not by default.

## Commands and tool use

- Scope before running: target the path, package, file, or test that matters
  instead of the whole repo. `rg pattern src/` beats a repo-wide search;
  one test file beats the full suite until the final check.
- Exclude heavy dirs (`node_modules`, `.git`, `dist`, `build`, `target`,
  `.venv`, vendor). Prefer `rg`/`fd`, which respect `.gitignore`.
- Limit output: `head`, `--max-count`, `-l`, `git log -n 20`, `--oneline`,
  quiet flags. Read the needed line range, not whole large files.
- Reuse what is known. Do not rerun a command, reread a file, or re-search
  when the result is already in context and nothing changed.
- Batch independent calls in one step; chain dependent ones. Avoid polling
  and sleep loops; wait on a completion signal instead.
- Prefer incremental and cached work: watch/incremental builds, `--changed`
  or affected-only test modes, dependency caches, lockfile installs
  (`npm ci`, `pnpm install --frozen-lockfile`).
- Avoid heavy operations unless required: full clean rebuilds, `docker
  build --no-cache`, reinstalling dependencies, full clones (use
  `--depth 1` or `--filter=blob:none` when history is not needed),
  downloading large artifacts, spinning up extra services.
- Stop long-running processes you started (dev servers, watchers,
  containers) when done.
- Spawn subagents or parallel workers only when the work is truly
  independent and large enough to pay for their overhead.

## Implementation

- Choose the right algorithm and data structure first. Watch for hidden
  O(n^2): lookups in arrays inside loops (use a Set/Map), repeated string
  concatenation, re-sorting, nested scans.
- Do not do work twice: hoist invariants out of loops, cache expensive pure
  results when reused, avoid recomputing derived data on every call/render.
- I/O is the usual bottleneck: avoid N+1 queries, batch requests, select only
  needed columns, paginate, add indexes for real query patterns, reuse
  connections.
- Stream or chunk large data instead of loading it fully into memory.
- Keep dependencies lean. Prefer the standard library and platform features
  over adding a package; check size and transitive deps before adding one.
- Frontend: ship less JS, lazy-load heavy parts, avoid needless re-renders,
  size and compress images, avoid layout thrash and unbounded animations.
- Clean up: close files, sockets, and handles; clear timers and listeners;
  bound caches and queues so memory cannot grow without limit.
- Prefer async/non-blocking I/O in servers and UIs; never block the main
  thread with heavy sync work.
- Default to modest resource settings (worker counts, pool sizes, batch
  sizes) that scale with available cores/memory rather than assuming a
  fast machine.

## Balance

- Do not micro-optimize code that is not hot or not measured. Readability
  wins where cost is negligible.
- When performance matters, measure (profiler, timing, `EXPLAIN`, bundle
  analyzer) before and after instead of guessing.
- If the efficient path is not possible or costs too much complexity, take
  the heavier path and state briefly why.
- In reviews, flag concrete resource problems (N+1, unbounded memory, leaks,
  blocking calls, bloated deps) with their trigger and impact.
