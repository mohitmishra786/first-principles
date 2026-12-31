---
name: first-principles-optimization
description: Measure and improve a working implementation against a matched baseline with correctness and cost checks. Skip defect isolation and unmeasured architecture speculation.
---

# Is the change worth keeping?

Define a user-visible metric and acceptance threshold, representative workload and correctness constraints. Freeze inputs and revision. Resolve wrong outputs before tuning.

1. Establish a repeatable baseline. Identify the hot operation by profiling or counting work. Estimate the ceiling on overall gains from its fraction of elapsed time. Say what would falsify the bottleneck hypothesis.
2. Change one mechanism. Verify identical semantics including ordering, duplicate handling, edge cases and errors. Account for setup, memory, reuse, invalidation and downstream work.
3. Alternate matched trials. Specify timing boundary, warm-up, units, sample count, typical value and spread. Test an unfavorable distribution too. Use fresh processes for cold-start claims. Never present a noisy local microbenchmark as a production guarantee.
4. Report before and after, absolute and relative change, costs, decision and reversal condition. Stop once the goal is met or further work lacks evidence. Without measurements give a reproducible plan and mark gains unverified.

Try the [lookup experiment](examples/guide.md) and [benchmark](examples/demo.py).

For a proposed speedup, check its break-even workload, critical path and resource cost. [Decision guide](references/decisions.md) · [Experiment](examples/experiment.py).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
