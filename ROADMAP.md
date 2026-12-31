# Delivery roadmap

The first four waves established 13 skills. Wave 5 tested their limits. Wave 6
added 18 skills for deciding, communicating, software design and low-level systems. See the [catalog](README.md) for working examples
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
| 6 | foundations/reasoning | first-principles | Bound what a change can achieve before designing it, then find the step that cannot be split. |
| 6 | foundations/decisions | first-principles-deciding, first-principles-planning | Solve for the input that reverses a choice. Test the belief that could end a plan before the expensive work. |
| 6 | foundations/research | first-principles-analyzing | Reverse a total by comparing within groups, and explain when splitting misleads. |
| 6 | communication/writing | first-principles-writing, first-principles-documenting | Shorten a text without losing who must act. Follow a page from a clean start. |
| 6 | communication/speaking | first-principles-presenting, first-principles-talking | Cut a talk without removing support for its conclusion. Find a trade that beats the middle. |
| 6 | engineering/design | first-principles-algorithms, first-principles-data-modeling, first-principles-api-design | Compare with an exhaustive oracle. Refuse an impossible state. Judge a change from both sides. |
| 6 | engineering/quality | first-principles-testing, first-principles-security | Name a wrong program that still passes. Refuse another user's record. |
| 6 | systems/machine | first-principles-concurrency, first-principles-memory, first-principles-systems-programming | Try every order of steps. Count the blocks that move. Read a complete message from a real pipe. |
| 6 | systems/failure | first-principles-durability, first-principles-distributed-systems | Stop a save at every step. Lose the request and the reply. |

## What earns a place?

Follow the [lesson proposal procedure](CONTRIBUTING.md) and
[evidence for acceptance](CONTRIBUTING.md) before drafting a skill. The outcome
is to extend an existing lesson, add an optional guide, introduce a distinct
skill, decline or defer.

The owner approved Wave 6 as one body of work before the
[effectiveness question](STATUS.md) was settled. That exception does not extend
to later additions. The next work is to test the 31 skills that exist, and to
merge or retire those that do not help under the [maintenance guide](MAINTAINING.md).

## How the software skills were chosen

A program keeps state, shares it, moves it over a distance, survives failures,
hides decisions behind interfaces and acts for people with different rights.
Each of these forces a question that no language or product removes.

| What cannot be avoided | Question | Skill |
| --- | --- | --- |
| Work grows with input | What must every solution do? | algorithms |
| State must agree with itself | Can this data contradict itself? | data-modeling |
| Others depend on you | What can a caller rely on? | api-design |
| Some callers are hostile | Who can make this happen? | security |
| Mistakes are silent | Would this test notice? | testing |
| Bytes have size and distance | Which bytes move, and which stay? | memory |
| Several parties act at once | Which order breaks the rule? | concurrency |
| The kernel stands between you and the device | What did the kernel promise? | systems-programming |
| Power fails | What is left if it stops here? | durability |
| Messages get lost | What can this machine know? | distributed-systems |

## Open investigations

These are subjects without their own lesson. Try the nearest route first. Demand
has yet to be measured.

| Area | Decision and distinguishing observation | Start with |
| --- | --- | --- |
| Observability | Would sampling hide a breach? Replay known failures through the sampler and compare alerts with the full stream. | Testing and analyzing |
| Compilers and languages | Does a transformation preserve evaluation order? Compare observable side effects before and after. | Reading C or Rust |
| Processors and accelerators | Is a slowdown caused by dependencies, prediction or memory? Vary one and collect its counter. | Memory and optimization |
| Machine learning evaluation | Did a change improve answers on new documents? Split by origin and remove duplicates that contain answers. | Analyzing |
| Cloud placement | Can the remaining zones carry the load after one is lost? Check a plan against current provider limits. | System design |
| Product design | Can a participant finish a task after a control moves? Separate completion from preference. | Analyzing and talking |
| Mathematics and physics | Derive a bound, check units and a limiting case. | Thinking |

No additional skill or release date is implied by this plan.
