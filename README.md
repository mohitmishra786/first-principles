# First Principles

A growing collection of first-principles knowledge and agent skills for understanding, researching, and building things from fundamentals.

Start with a decision you need to make. Read the worked example, change one
input, then check your prediction. Each example is also packaged for an
assistant to use independently.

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

Read a worked example or invoke the linked skill by name with the sample question.

### Foundations

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-thinking](skills/foundations/reasoning/first-principles-thinking/SKILL.md) | [Test necessity](skills/foundations/reasoning/first-principles-thinking/examples/guide.md) | Do four interviews really require four interviewers? |
| [first-principles-research](skills/foundations/research/first-principles-research/SKILL.md) | [Reconcile conflicting sources](skills/foundations/research/first-principles-research/examples/guide.md) | Two reports quote the same draft. How many observations do I have? |
| [first-principles-learning](skills/foundations/learning/first-principles-learning/SKILL.md) | [Teach for transfer](skills/foundations/learning/first-principles-learning/examples/guide.md) | Teach me to combine rates, then check my understanding in a new setting. |

### Reading and building software

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-reading-c](skills/engineering/languages/first-principles-reading-c/SKILL.md) | [Trace a swap](skills/engineering/languages/first-principles-reading-c/examples/trace.md) | What happens when both swap arguments point to the same integer? |
| [first-principles-reading-rust](skills/engineering/languages/first-principles-reading-rust/SKILL.md) | [Move a print across a mutation](skills/engineering/languages/first-principles-reading-rust/examples/trace.md) | Why does moving a print below push_str prevent compilation? |
| [first-principles-code-reading](skills/engineering/comprehension/first-principles-code-reading/SKILL.md) | [Trace a single routine](skills/engineering/comprehension/first-principles-code-reading/examples/guide.md) | Which readings reach the probe before the loop returns? |
| [first-principles-codebase-understanding](skills/engineering/comprehension/first-principles-codebase-understanding/SKILL.md) | [Follow a request across modules](skills/engineering/comprehension/first-principles-codebase-understanding/examples/guide.md) | Where does an accepted order actually get stored? |
| [first-principles-technical-research](skills/engineering/research/first-principles-technical-research/SKILL.md) | [Evaluate a cache claim](skills/engineering/research/first-principles-technical-research/examples/decision.md) | Can a 20% cache hit rate cut request time by 10%? |
| [first-principles-system-design](skills/engineering/design/first-principles-system-design/SKILL.md) | [Size for recovery](skills/engineering/design/first-principles-system-design/examples/guide.md) | How many upload connections clear this backlog within 75 seconds? |
| [first-principles-building](skills/engineering/construction/first-principles-building/SKILL.md) | [Reject a full queue without losing jobs](skills/engineering/construction/first-principles-building/examples/contract.md) | Build a three-job queue that rejects overflow without losing accepted jobs. |

### Investigating changes

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-debugging](skills/engineering/diagnostics/first-principles-debugging/SKILL.md) | [Isolate a state leak](skills/engineering/diagnostics/first-principles-debugging/examples/guide.md) | Why do separate tickets share one list of tags? |
| [first-principles-optimization](skills/engineering/diagnostics/first-principles-optimization/SKILL.md) | [Measure a lookup change](skills/engineering/diagnostics/first-principles-optimization/examples/guide.md) | Is indexing worthwhile if each request contains only one lookup? |
| [first-principles-code-review](skills/engineering/quality/first-principles-code-review/SKILL.md) | [Review a behavioral regression](skills/engineering/quality/first-principles-code-review/examples/guide.md) | Can this new default accidentally turn a zero-row request into a full page? |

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
Use an authenticated checkout of the continuation branch.

```sh
git clone --branch feature/waves-2-4 https://github.com/mohitmishra786/first-principles.git
cd first-principles
```

With Node.js and npm, run the following from that checkout. Set PROJECT to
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

The four waves cover 13 independently installable skills and 52 public prompts.
The strict suite checks runnable examples, transfer cases, failure detection
and evaluation inputs. Run `python3 tools/discovery.py` separately to compare
the CLI listing and verify all 13 installs in disposable projects. It may use
npm to fetch the pinned CLI. Answer quality and automatic selection in live
Codex sessions remain unconfirmed. See [test evidence](STATUS.md)
and the [manual comparison guide](evals/README.md) for fresh-session review.

See the [delivery checklist](PROGRESS.md), [design decisions](DESIGN.md), [contribution guide](CONTRIBUTING.md)
and [roadmap](ROADMAP.md). The owner still needs to choose a license before
public reuse.
