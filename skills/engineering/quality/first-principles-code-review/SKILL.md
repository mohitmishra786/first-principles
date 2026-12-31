---
name: first-principles-code-review
description: Review a patch for behavioral changes and assess whether claimed regressions follow from the diff. Cite locations, impact and a distinguishing test. Skip greenfield implementation.
---

# Which behavior did this change break?

Identify base and proposed revisions, affected callers, invariants and intentional contract changes. Read surrounding code and tests. If only a snippet is supplied, bound conclusions to it.

1. Map each changed decision or side effect to the affected inputs. For comparisons, test just below, at and above the boundary. Consider empty inputs, retries, partial writes and error exits when relevant.
2. Hold input and environment constant across versions. Establish reachability, changed result and a real consequence. Distinguish a preexisting issue from one introduced here. Confirm which version the requirement supports.
3. Lead with actionable findings ordered by impact. Cite the changed file and line or symbol, triggering input, old and new behavior, affected caller, and a minimal regression assertion. Suggest the smallest correction. Label unrun checks.
4. Stop after supported findings and residual risks. If none are established, state the reviewed scope and checks. Keep style preferences and hypothetical concerns out of the defect list.

Read the [review](examples/guide.md), [base](examples/base.py), [patch result](examples/proposed.py) and [comparison](examples/demo.py).

When a patch looks equivalent on successful input, check exceptional exits, old callers and concurrent use. [Decision guide](references/decisions.md) · [Experiment](examples/experiment.py).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
