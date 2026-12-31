---
name: first-principles-codebase-understanding
description: Trace requests across components or choose probes at service, cache and storage boundaries. Resolve runtime wiring in existing systems. Skip single-expression tracing and greenfield design.
---

# Where does the work happen?

Anchor the question in a revision, deployment mode, concrete input and observable effect. Identify the entry point from routing, registration, a command or a test.

1. Trace forward by following the data and backward from the effect. For each edge record file and symbol, payload, and evidence such as a direct call, configured binding or correlated trace. Resolve injected dependencies where the runtime assembles them.
2. Mark asynchronous hops and transaction boundaries. Carry one identifier across transformations. Distinguish submission, dispatch, write, commit and visibility. Note retry and failure edges relevant to the request.
3. Challenge the inferred path using a bypass, alternate configuration or controlled failure. A test double can prove a call occurred while leaving production behavior unresolved.
4. Return a compact, cited path, the owner of the effect, a reproducible probe and any unconfirmed edge. Stop at the requested observable or first unsupported hop. Avoid an unrelated directory tour.

Read the [walkthrough](examples/guide.md), [wiring](examples/demo.py), [publisher](examples/api.py) and [consumer](examples/worker.py).

For async work, verify the point of durable effect and look for implicit coupling through keys or schemas. [Decision guide](references/decisions.md) · [Experiment](examples/experiment.py).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
