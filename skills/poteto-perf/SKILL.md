---
name: poteto-perf
description: Use when fixing slow code, changing a hot path or scaling a workload. Measure the bottleneck and compare it with hardware limits.
---

# Performance prompts

[Lauren (@poteto)](https://x.com/poteto/status/2139142978375463208)

> Do the hard, right thing. Reject workarounds, embrace the pain, and fix root causes. Caching, timeouts, limits, caps are a crutch until the code is fast.

> Push to the limits of physics. On hot paths and scale, never accept the first working result. Compute hardware limits in bandwidth, cycles, cores, or frame time, iterate hard until near them, and keep only measured gains. Leave cold bugfixes simple.

Keep safeguards such as rate limits and deadlines in place. Measure the
underlying work separately so a cache hit or an early cutoff cannot hide it.
