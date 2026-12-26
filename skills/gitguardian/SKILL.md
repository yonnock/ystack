---
name: gitguardian
description: Verify GitGuardian PR checks, investigate secret alerts, or rescan commits.
---

Check GitGuardian Security Checks on the current PR head. Only success counts.
Missing, pending, skipped, or no API matches do not prove a clean scan.

- For each flagged commit: `gitguardian find --sha SHA`, then `gitguardian incident ID`.
- Auth failure: `gitguardian status`. Requested rescan: `gitguardian scan BASE..HEAD` sends diffs to GitGuardian.
- Report commit, path, detector and incident link, never secret values. Change incidents only with explicit approval.
