# First Principles

[![Skill checks](https://github.com/mohitmishra786/first-principles/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/mohitmishra786/first-principles/actions/workflows/check.yml)
[![License MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/mohitmishra786/first-principles/blob/main/LICENSE)

**Can you predict when a good engineering decision will stop working?**

First Principles is a collection of 13 engineering lessons that also work
as agent skills. Each lesson starts with a decision, explains the rule
behind it and gives you an experiment that changes one assumption.
You can read the lessons here without installing anything.

[Browse the catalog](https://github.com/mohitmishra786/first-principles#catalog) · [Install one skill](https://github.com/mohitmishra786/first-principles#install-one-skill-in-a-project) · [Check the evidence](STATUS.md)

## Quick start

From a [local checkout](https://github.com/mohitmishra786/first-principles#get-the-examples), run a small Python experiment. First predict which
approach wins when every lookup misses. Then predict what happens when
the only lookup finds the first item.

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
This estimate uses invented inputs. To learn how slow the slowest 5% of requests are, measure the latency distribution.

Reproduce the three hit rates from the checkout with Python.

```sh
python3 skills/engineering/research/first-principles-technical-research/examples/cache_model.py
```

## Choose a learning path

**New to engineering?** Start with the [room scheduling puzzle](skills/foundations/reasoning/first-principles-thinking/examples/guide.md).
Write down a schedule that meets the deadline. Next, [combine two rates](skills/foundations/learning/first-principles-learning/examples/guide.md)
and explain what each number counts. Finish by [tracing a loop](skills/engineering/comprehension/first-principles-code-reading/examples/guide.md).
Predict the last value the loop reads before running it.

**Working on a service?** [Follow an accepted order](skills/engineering/comprehension/first-principles-codebase-understanding/examples/guide.md)
from the request to storage. Check [what survives a retry](skills/engineering/comprehension/first-principles-codebase-understanding/references/decisions.md),
then [size the recovery capacity](skills/engineering/design/first-principles-system-design/examples/guide.md).
Write down which observation would change your design.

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
| [first-principles-building](skills/engineering/construction/first-principles-building/SKILL.md) | [Reject a full queue without losing jobs](skills/engineering/construction/first-principles-building/examples/contract.md) · [Decision guide](skills/engineering/construction/first-principles-building/references/decisions.md) | Build a queue for three jobs that rejects overflow without losing accepted jobs. |

### Investigating changes

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-debugging](skills/engineering/diagnostics/first-principles-debugging/SKILL.md) | [Isolate a state leak](skills/engineering/diagnostics/first-principles-debugging/examples/guide.md) · [Decision guide](skills/engineering/diagnostics/first-principles-debugging/references/decisions.md) | Why do separate tickets share one list of tags? |
| [first-principles-optimization](skills/engineering/diagnostics/first-principles-optimization/SKILL.md) | [Measure a lookup change](skills/engineering/diagnostics/first-principles-optimization/examples/guide.md) · [Decision guide](skills/engineering/diagnostics/first-principles-optimization/references/decisions.md) | Is indexing worthwhile if each request contains only one lookup? |
| [first-principles-code-review](skills/engineering/quality/first-principles-code-review/SKILL.md) | [Review a behavioral regression](skills/engineering/quality/first-principles-code-review/examples/guide.md) · [Decision guide](skills/engineering/quality/first-principles-code-review/references/decisions.md) | Can this new default accidentally turn a request for zero rows into a full page? |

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
explicit skips. Strict mode makes those skips failures. Set `CC` to the name
or path of one compiler to select it, for example `CC=clang`. Arguments in
`CC` are rejected. Review source before running checks on contributions.

## Install one skill in a project

From the project where you want to use the skill, run the following
with a security-patched Node.js release (22.20 or newer) and npm.
Git needs read access while this repository is private. Check for an
existing copy before installing.

```sh
DISABLE_TELEMETRY=1 npm_config_ignore_scripts=true npm_config_audit=false \
  npx --yes skills@1.12.2 add https://github.com/mohitmishra786/first-principles.git --skill first-principles-reading-c -a opencode --copy -y
```

This installs the C lesson in `.agents/skills/first-principles-reading-c/`
and records it in `skills-lock.json`. Replace `opencode` with `codex`
to target Codex. For another lesson, substitute its name from the catalog.

Open a fresh session. Try asking “What happens when both arguments to a
C swap point at the same integer?” Check whether the client actually
loaded the skill. In Codex, you can explicitly request it by starting
the prompt with `$first-principles-reading-c`.

## Get the examples

For a local copy of every lesson and the test tools, use Git.

```sh
git clone --branch main https://github.com/mohitmishra786/first-principles.git
cd first-principles
DISABLE_TELEMETRY=1 npm_config_ignore_scripts=true npm_config_audit=false \
  npx --yes skills@1.12.2 add . --list
```

The last command is optional. For a manual install, use a clean
checkout. Inspect the chosen skill directory for local files before
copying it into your client's project skills directory. Keep its LICENSE,
examples and references alongside `SKILL.md`.

## What has been tested?

There are 13 independently installable skills and 156 evaluation prompts.
The strict suite checks runnable examples, transfer cases, failure detection
and evaluation inputs. Run `python3 tools/discovery.py` separately to compare
the CLI listing and verify all 13 installs in disposable projects. It may use
npm to fetch the pinned CLI. Answer quality and automatic selection in live
Codex sessions remain unconfirmed. See [test evidence](STATUS.md)
and the [manual comparison guide](evals/README.md) for fresh-session review.

The [compatibility and context report](COMPATIBILITY.md) distinguishes tested
installation paths from runtime support. The [audit](AUDIT.md) explains
which errors each skill is designed to catch.

## Frequently asked questions

**Which lesson should I use for slow code?** If the result is wrong, start
with debugging. If it is correct and too slow, measure it with optimization.
For a claim about a technology you have yet to adopt, use technical research.

**Will these skills improve every answer?** We have verified example behavior
and installation. The [evaluation record](STATUS.md) explains which model
comparisons still need evidence.

## Troubleshooting

**Git reports that it cannot find the repository.** Check the URL and your
GitHub account's access. Keep tokens out of commands and issue reports.

**The skill is missing in a session.** Check the project root and the installed
directory for `SKILL.md`. Start a fresh session and check the client's skill
list. A successful copy alone cannot confirm activation.

**The checks skip a language.** Run `cc --version` and `rustc --version`.
Install the missing compiler and linker, then repeat the strict check.

## Contribute

Found an explanation that fails on a real input? Start with the smallest
counterexample and the result you expected. The [contribution guide](CONTRIBUTING.md)
covers correcting an explanation, proposing a lesson, changing tools and
review requirements. The [maintenance guide](MAINTAINING.md) covers reviewer
triage, corrections, retirement and versioning. The
[delivery checklist](PROGRESS.md), [design decisions](DESIGN.md) and
[roadmap](ROADMAP.md) record the project's state and plans.

Read the [code of conduct](CODE_OF_CONDUCT.md) before contributing.
Use the [security reporting instructions](SECURITY.md) for sensitive findings.
See the [changelog](CHANGELOG.md) for changes awaiting release.

## License

The code, lessons and skill instructions use the [MIT License](https://github.com/mohitmishra786/first-principles/blob/main/LICENSE).
Keep the copyright and permission notices with copies or substantial portions.
External references retain their own terms.
