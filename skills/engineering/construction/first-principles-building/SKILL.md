---
name: first-principles-building
description: Build a small working system from constraints, observable behavior and boundary tests. Skip explanation-only requests about existing code.
---

# Build from the contract

Start with what the caller must observe. Use existing project conventions.
Clarify only choices that change correctness or cost, such as what counts
toward capacity, permitted data loss, parallel callers or survival after restart.

1. Write a distinguishing acceptance trace before implementation. Include
   ordinary operation, the first boundary crossing and what state survives a
   failure. Name an invariant that every public operation must preserve.
2. Pick the smallest existing component whose semantics fit. Check defaults
   for silent eviction, blocking, ambiguous sentinel values and invalid
   inputs. If a thin wrapper is needed, state exactly what it adds.
3. Implement a runnable slice. Keep the state change and its result together.
   A check followed by a write can race under concurrency. Test failure,
   recovery, reuse and the smallest valid size.
4. Deliver code, a repeatable command, observed results or explicit limits,
   and one condition under which the design should change. Stop when the
   agreed behavior is covered. Avoid infrastructure for speculative needs.

See the [queue contract](examples/contract.md), [implementation](examples/jobs.py)
and [boundary tests](examples/test_jobs.py).

If a limit includes active work or concurrent producers, decide when capacity is released before choosing the container. [Decision guide](references/decisions.md) · [Experiment](examples/experiment.py).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
