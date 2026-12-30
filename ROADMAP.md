# Delivery roadmap

The first four waves established 13 skills. Wave 5 tested their limits. See the [catalog](README.md) for working examples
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
| 5 | All 13 existing skills | One decision guide, a second experiment and 12 public prompts per skill | Challenge the original rule on another input, verify installed copies and keep incompatible trials separate. |

## What earns a place?

Follow the [lesson proposal procedure](CONTRIBUTING.md) and
[evidence for acceptance](CONTRIBUTING.md) before drafting a skill. The outcome
is to extend an existing lesson, add an optional guide, introduce a distinct
skill, decline or defer. First resolve the open [effectiveness question](STATUS.md).
Run matched explicit and automatic trials on the existing collection, starting
with transfer and competing-skill cases. Investigate incorrect decisions,
misrouting and excessive work before expanding the catalog.

Effectiveness claims stay open until fresh matched trials and independent
scoring exist; see the [review guide](evals/README.md) and [design notes](DESIGN.md).
Merge overlapping routes or retire a harmful one after reproducing the issue
and preserving its regression cases under the [maintenance guide](MAINTAINING.md).

## Investigations in suggested order

These priorities reflect how readily the current experiments can expose a
wrong answer. They are hypotheses about useful additions. Demand has yet to
be measured. Each row gives a reason to try the existing route first.

| Priority and area | Decision and distinguishing observation | Start with |
| --- | --- | --- |
| 1 · Databases and storage engines | Can two writers both commit after reading the same balance? Compare controlled histories at two isolation levels. Distinguish commit visibility from crash recovery by reopening a durable log. | Codebase understanding |
| 1 · Software testing and developer tooling | Does a test actually detect a broken build rule? Change a dependency, compare incremental and clean output and deliberately omit the dependency. | Building and code review |
| 1 · Algorithms and data structures | Can a streaming window preserve duplicates within a memory bound? Compare against an exhaustive oracle and count live elements under adversarial order. | Optimization |
| 2 · Programming languages and compilers | Does a transformation preserve evaluation order? Check the language rule and compare the observable side effects before and after lowering. | Reading C or Rust |
| 2 · Operating systems and computer architecture | Is a slowdown driven by page faults or cache locality? Vary page residency separately from stride and collect the relevant counters. | Optimization |
| 2 · Networking and distributed systems | Can a timed-out write be retried? Drop only the acknowledgement and inspect durable effects after replay and failover. | Codebase understanding and system design |
| 2 · Observability and reliability engineering | Would sampling hide a service objective breach? Replay known failures through the sampler and compare alerts with the full event stream. | Debugging and system design |
| 3 · Infrastructure and cloud engineering | Can the remaining zones handle a zone loss within quota and budget? Check a placement plan against dated provider limits, prices and a recovery drill. | System design |
| 3 · Machine learning and AI engineering | Did retrieval improve answers on new documents? Split by document lineage, remove an answer-bearing duplicate and repeat blinded scoring under a fixed budget. | Technical research |

## Beyond engineering

Begin with verifiable transformations and controlled contrasts. For questions
of judgment, record who evaluated the result and where reviewers disagree.

| Area | Candidate check | Existing route to challenge |
| --- | --- | --- |
| Mathematics, physics and scientific reasoning | Derive a bound, check units and a limiting case, then identify an observation that separates two explanations. | Thinking and research |
| Economics, business and decision-making | Recompute a break-even decision under a changed opportunity cost and test whether the recommendation reverses. | Thinking |
| Product development and design | Observe whether a participant can complete a task after a control moves. Separate completion from preference and look for accessibility regressions. | Research |
| Writing and communication | Shorten a handoff while preserving quotations, uncertainty and responsibility. Ask an unfamiliar reader who must act and when. | Research and learning |
| Education and personal knowledge management | Compare delayed retrieval and application on an unfamiliar problem after indexing notes versus practicing recall. Control prior exposure. | Learning |

No additional skill or release date is implied by this plan.
