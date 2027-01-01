---
name: capacity
description: Check available CPU, RAM, disk and resource pressure before starting threads, delegating or running parallel jobs. Compare machines without scheduling work.
---

## Check once per batch

In T3, use the built-in tools. No SSH or terminal setup is needed.

1. Call `t3_environment_links` once. Include the current machine, which the
   list omits. Keep unreachable and expired links marked as such.
2. Call `t3_environment_read` locally (no arguments) and in parallel for each
   reachable `environmentId`. Use only the ID, label and `machine`, not the
   preferences. A missing reading is unknown, not zero. Keep the other results.
3. Compare free CPU (`100 - cpuUsedPercent`) and `cpuCount`, available RAM
   (`memoryAvailableGb`), `diskFreeGb` and `pressure` (CPU, memory, I/O, disk).
   A null CPU reading can mean the sampler just started. Retry once after a few
   seconds if it matters. Don't equate load average with CPU utilization.

Outside T3, or if a reading is missing, run `ystack capacity --json`.
See [terminal setup and recovery](references/terminal.md). With neither
interface, check available hosts directly and state any gaps.

## Decide where to work

Honor the requested host, access, project, provider and device requirements
first. Compare only eligible machines. For CPU-bound jobs, compare free
logical CPUs (free fraction × count), not percentages alone. For builds,
leave room for peak RAM and disk use. Check the actual work volume separately
if it differs from the reported disk.

Prefer a less constrained machine for independent work. If all are busy,
stagger heavy steps and keep light work moving. Don't count an unknown host
as idle. Factor in jobs just started but not yet visible. Recheck before the
next wave. This is a snapshot, not a reservation or permission to launch,
change access or enable automatic routing. Provider quotas are separate.
