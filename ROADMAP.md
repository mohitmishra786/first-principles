# Delivery roadmap

All four waves are implemented. Each row describes the behavior that
justified a separate leaf. See the [catalog](README.md) for working examples
and [design notes](DESIGN.md) for the evidence behind the boundaries.

| Wave | Domain and family | Delivered skills | Distinguishing test |
| --- | --- | --- | --- |
| 1 | engineering/languages | first-principles-reading-c, first-principles-reading-rust | Trace pointer writes in C and predict a Rust borrow conflict after a single edit. |
| 1 | engineering/research | first-principles-technical-research | Separate a component saving from the end-to-end decision. |
| 1 | engineering/construction | first-principles-building | Reject an offer while retaining every accepted job. |
| 2 | foundations/reasoning | first-principles-thinking | Find a counterexample that removes a supposed constraint. |
| 2 | foundations/research | first-principles-research | Reconcile conflicting sources while preserving justified uncertainty. |
| 2 | foundations/learning | first-principles-learning | Teach a concept and test transfer on an unfamiliar case. |
| 3 | engineering/comprehension | first-principles-code-reading, first-principles-codebase-understanding | Contrast tracing local control flow with following a request across modules. |
| 3 | engineering/design | first-principles-system-design | Derive the simplest design as scale and reliability constraints change. |
| 4 | engineering/diagnostics | first-principles-debugging, first-principles-optimization | Reproduce and isolate a cause, then separately measure improvement against a baseline. |
| 4 | engineering/quality | first-principles-code-review | Locate a behavioral regression, cite affected code and propose a failing test. |

## Expansion criteria

For a new task, try the nearest existing example and collect a case it
cannot handle. Extend that skill if the same mechanism and check still
apply. Keep a separate leaf when the decision, evidence or failure test
changes. The [contribution guide](CONTRIBUTING.md) describes the review
process. No additional wave or public release is scheduled.
