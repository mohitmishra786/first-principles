---
name: first-principles-code-reading
description: Predict local control flow, short circuits and side effects inside one routine. Skip cross-component instrumentation and language-specific ownership questions.
---

# Which expressions actually execute?

Start with the input, language semantics and the observable the reader cares about. Mark the routine boundary. State any assumption about a callee whose body is missing.

- Record bindings, object identities and incoming state. Split compound predicates into ordered tests. For lazy iterators track each requested element. A syntactic call can be skipped.
- Follow one path, recording only changed state, emitted effects and the next branch. Distinguish continuing a loop, leaving it and leaving the function. Check cleanup and exception paths before reporting an exit.
- Give the result and observable effects separately. Cite the decisive expressions. Vary one input to force the unvisited edge. A trace explains this execution, while an all-input claim needs an invariant or exhaustive cases.
- Stop at the routine boundary unless hidden behavior controls the answer. Identify the exact missing contract in that case.

See [short-circuit tracing](examples/guide.md) and [source](examples/demo.py).

For suspended work or nested calls, record the next continuation and cleanup owner. [Decision guide](references/decisions.md) · [Experiment](examples/experiment.py).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
