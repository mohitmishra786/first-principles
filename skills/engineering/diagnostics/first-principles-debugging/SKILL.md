---
name: first-principles-debugging
description: Isolate a reported failure with a minimal reproducer, discriminating probe and regression test. Skip ordinary explanations and performance tuning without a defect.
---

# Find the first wrong state

Establish expected behavior from the contract, then record actual behavior, revision, inputs and environment. Reproduce safely on a disposable fixture. Preserve failure order, randomness or concurrency if removing them hides the defect.

1. Pair one failing case with the nearest passing control. Reduce one dimension at a time. If intermittent, count attempts and describe what remains uncontrolled.
2. Locate the first divergence, even when the exception is later. Propose competing causes and predict different observations before probing. For state leaks, compare object identity, allocation time and lifetime. For I/O compare the value at each boundary.
3. Intervene at the suspected cause. Confirm the old reproducer fails for the intended reason, then apply the smallest contract-preserving change. Rerun the reproducer and an adjacent behavior that a shortcut could break.
4. Report reproduction, evidence, cause, patch and regression results. Stop at the strongest supported claim. If uncertain, name the next observation that would separate the remaining hypotheses.

Try the [leak investigation](examples/guide.md) and [before and after](examples/demo.py).

For intermittent failures, force a competing schedule and check whether instrumentation perturbs it. [Decision guide](references/decisions.md) · [Experiment](examples/experiment.py).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
