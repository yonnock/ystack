---
name: update-servers
description: On explicit request, update managed servers one at a time and verify service recovery. Ask before changing production.
disable-model-invocation: true
---

# Update servers

Respect the user's scope. For a fleet-wide request, build a fresh inventory
from SSH config and the files it includes, project infrastructure, provider
inventories and runbooks. Match aliases to hosts. Access alone does not mean
the user manages a server. Report uncertain ownership instead of making changes.

Start read-only. Check each host's role, dependencies, active work, pending
updates and recovery path. Record which services, containers, mounts and
health checks are working so you can tell new failures from existing ones.

**Ask once before changing production.** Include shared dependencies and
hosts of uncertain impact. Group the hosts, proposed updates, restarts,
risks, expected downtime and order in one request. Wait for explicit approval
of that plan. Invoking this skill is not approval.

Use each host's maintenance procedures and package manager for routine
system and security updates. Respect package holds and custom builds.
Major upgrades and application deployments need separate approval.

Work one host at a time in dependency order. Avoid interrupting active work.
Reboot only when needed and confirm the boot ID changed. After each update,
compare access, storage, services, containers and application health with the
baseline. If recovery fails, stop the rollout. Fix maintenance-related issues
within scope and verify recovery before continuing.

Recheck monitoring after its alert windows. Report each host's updates,
reboots, health and remaining issues, including skipped or unreachable hosts
and anything you could not verify.
