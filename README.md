# First Principles

Learn to test an engineering claim by predicting what will happen, changing
one assumption and checking the result. These 13 worked lessons double as
independently installable agent skills. You can read and run the examples
without an assistant.

## Try a real measurement

Is a set faster than scanning a Python list? In one local experiment with
5,000 IDs, building a set per batch cut median time for 400 misses from
16.697 ms to 0.140 ms. For a single match at the front, scanning won.
The cost of building the index changed the decision. [Inspect the measurement](DESIGN.md)
or run the [benchmark](skills/engineering/diagnostics/first-principles-optimization/examples/demo.py)
on your own machine.

```sh
python3 skills/engineering/diagnostics/first-principles-optimization/examples/demo.py
```

## Would a cache save 10%?

Suppose a request spends 40 ms on other work and 10 ms reading data.
Every lookup costs 1 ms and 20% of lookups hit. The new read takes 1 + 0.8 × 10 = 9 ms
on average. The request drops from 50 to 49 ms. That saves **10% of read
time and 2% of request time**. A 10% overall target requires saving 5 ms.
This is a synthetic estimate. It says nothing about p95.

Reproduce the three hit rates from the checkout with Python.

```sh
python3 skills/engineering/research/first-principles-technical-research/examples/cache_model.py
```

## Catalog

Open the worked example first. Predict what changes on the second input.
Each decision guide explains when the rule applies and where it breaks.
Follow the skill link for instructions and runnable experiments.

### Foundations

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-thinking](skills/foundations/reasoning/first-principles-thinking/SKILL.md) | [Test necessity](skills/foundations/reasoning/first-principles-thinking/examples/guide.md) · [Decision guide](skills/foundations/reasoning/first-principles-thinking/references/decisions.md) | Do four interviews really require four interviewers? |
| [first-principles-research](skills/foundations/research/first-principles-research/SKILL.md) | [Reconcile conflicting sources](skills/foundations/research/first-principles-research/examples/guide.md) · [Decision guide](skills/foundations/research/first-principles-research/references/decisions.md) | Two reports quote the same draft. How many observations do I have? |
| [first-principles-learning](skills/foundations/learning/first-principles-learning/SKILL.md) | [Teach for transfer](skills/foundations/learning/first-principles-learning/examples/guide.md) · [Decision guide](skills/foundations/learning/first-principles-learning/references/decisions.md) | Teach me to combine rates, then check my understanding in a new setting. |

### Reading and building software

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-reading-c](skills/engineering/languages/first-principles-reading-c/SKILL.md) | [Trace a swap](skills/engineering/languages/first-principles-reading-c/examples/trace.md) · [Decision guide](skills/engineering/languages/first-principles-reading-c/references/decisions.md) | What happens when both swap arguments point to the same integer? |
| [first-principles-reading-rust](skills/engineering/languages/first-principles-reading-rust/SKILL.md) | [Move a print across a mutation](skills/engineering/languages/first-principles-reading-rust/examples/trace.md) · [Decision guide](skills/engineering/languages/first-principles-reading-rust/references/decisions.md) | Why does moving a print below push_str prevent compilation? |
| [first-principles-code-reading](skills/engineering/comprehension/first-principles-code-reading/SKILL.md) | [Trace a single routine](skills/engineering/comprehension/first-principles-code-reading/examples/guide.md) · [Decision guide](skills/engineering/comprehension/first-principles-code-reading/references/decisions.md) | Which readings reach the probe before the loop returns? |
| [first-principles-codebase-understanding](skills/engineering/comprehension/first-principles-codebase-understanding/SKILL.md) | [Follow a request across modules](skills/engineering/comprehension/first-principles-codebase-understanding/examples/guide.md) · [Decision guide](skills/engineering/comprehension/first-principles-codebase-understanding/references/decisions.md) | Where does an accepted order actually get stored? |
| [first-principles-technical-research](skills/engineering/research/first-principles-technical-research/SKILL.md) | [Evaluate a cache claim](skills/engineering/research/first-principles-technical-research/examples/decision.md) · [Decision guide](skills/engineering/research/first-principles-technical-research/references/decisions.md) | Can a 20% cache hit rate cut request time by 10%? |
| [first-principles-system-design](skills/engineering/design/first-principles-system-design/SKILL.md) | [Size for recovery](skills/engineering/design/first-principles-system-design/examples/guide.md) · [Decision guide](skills/engineering/design/first-principles-system-design/references/decisions.md) | How many upload connections clear this backlog within 75 seconds? |
| [first-principles-building](skills/engineering/construction/first-principles-building/SKILL.md) | [Reject a full queue without losing jobs](skills/engineering/construction/first-principles-building/examples/contract.md) · [Decision guide](skills/engineering/construction/first-principles-building/references/decisions.md) | Build a three-job queue that rejects overflow without losing accepted jobs. |

### Investigating changes

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-debugging](skills/engineering/diagnostics/first-principles-debugging/SKILL.md) | [Isolate a state leak](skills/engineering/diagnostics/first-principles-debugging/examples/guide.md) · [Decision guide](skills/engineering/diagnostics/first-principles-debugging/references/decisions.md) | Why do separate tickets share one list of tags? |
| [first-principles-optimization](skills/engineering/diagnostics/first-principles-optimization/SKILL.md) | [Measure a lookup change](skills/engineering/diagnostics/first-principles-optimization/examples/guide.md) · [Decision guide](skills/engineering/diagnostics/first-principles-optimization/references/decisions.md) | Is indexing worthwhile if each request contains only one lookup? |
| [first-principles-code-review](skills/engineering/quality/first-principles-code-review/SKILL.md) | [Review a behavioral regression](skills/engineering/quality/first-principles-code-review/examples/guide.md) · [Decision guide](skills/engineering/quality/first-principles-code-review/references/decisions.md) | Can this new default accidentally turn a zero-row request into a full page? |

## Check the examples

Use Python 3.11+ with the standard library on Linux, a C17 compiler
(cc, gcc or clang) and rustc 1.58+ with a linker. No credentials or network
are needed for these checks.

```sh
python3 tools/check.py --all
python3 tools/check.py --skill first-principles-reading-c
python3 tools/check.py --all --strict
```

The first command runs every example in a separate temporary copy and checks
the packages, evaluation cases and test harness. Missing compilers produce
explicit skips. Strict mode makes those skips failures. Review source before
running checks on contributions.

## Install one skill in a project

You need read access to the [private repository](https://github.com/mohitmishra786/first-principles).
Use an authenticated checkout of main.

```sh
git clone --branch main https://github.com/mohitmishra786/first-principles.git
cd first-principles
```

With Node.js 22.20 or newer and npm, run the following from that checkout. Set PROJECT to
your destination project. Check for an existing copy before installing.

```sh
source_dir="$PWD"
npx --yes skills@1.12.2 add . --list
cd "${PROJECT:?Set PROJECT to the target project directory}"
npx --yes skills@1.12.2 add "$source_dir" --skill first-principles-reading-c -a codex --copy -y
```

This copies the C leaf under `.agents/skills/` and writes a project lockfile.
Open a fresh Codex session in that project. Try
`$first-principles-reading-c Why does swap(&x, &x) keep the old value?`
Use the [Codex skills guide](https://developers.openai.com/codex/skills/)
to check discovery. The offline alternative is to copy just the selected
leaf directory under the project's `.agents/skills/`.

## What has been tested?

There are 13 independently installable skills and 156 public prompts.
The strict suite checks runnable examples, transfer cases, failure detection
and evaluation inputs. Run `python3 tools/discovery.py` separately to compare
the CLI listing and verify all 13 installs in disposable projects. It may use
npm to fetch the pinned CLI. Answer quality and automatic selection in live
Codex sessions remain unconfirmed. See [test evidence](STATUS.md)
and the [manual comparison guide](evals/README.md) for fresh-session review.

The [compatibility and context report](COMPATIBILITY.md) distinguishes tested
installation paths from runtime support. The [audit](AUDIT.md) explains
which errors each skill is designed to catch.

## Contribute

Found an explanation that fails on a real input? Start with the smallest
counterexample and the result you expected. The [contribution guide](CONTRIBUTING.md)
covers reporting a problem, adding a check and proposing a skill. See the
[delivery checklist](PROGRESS.md), [design decisions](DESIGN.md) and
[roadmap](ROADMAP.md).

## License

The code, lessons and skill instructions use the [MIT License](https://github.com/mohitmishra786/first-principles/blob/main/LICENSE).
Keep the copyright and permission notices with copies or substantial portions.
External references retain their own terms.
