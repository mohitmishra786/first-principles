# First Principles

[![Skill checks](https://github.com/mohitmishra786/first-principles/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/mohitmishra786/first-principles/actions/workflows/check.yml)
[![License MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/mohitmishra786/first-principles/blob/main/LICENSE)

**Work out what must be true, then think, decide, build and explain from there.**

First Principles is a collection of 31 short skills for AI agents that you
can also read as lessons. Each one starts from a question people really ask,
gives a few steps and includes a small example that shows where the obvious
answer breaks.

[Install](#install-everything) · [Browse the catalog](#catalog) · [See what was tested](#what-has-been-tested)

## Problems these skills are for

| What goes wrong | Start with |
| --- | --- |
| We are building the solution someone asked for, and nobody checked the problem | `first-principles` |
| A number moved and everyone already has an explanation | `first-principles-analyzing` |
| We keep comparing options and never decide | `first-principles-deciding` |
| The risky part of the plan is discovered last | `first-principles-planning` |
| The summary reads well and has lost who must act | `first-principles-writing` |
| Tests are green and the bug still shipped | `first-principles-testing` |
| It works until two people do it at once | `first-principles-concurrency` |
| It timed out and nobody knows if it happened | `first-principles-distributed-systems` |

## One problem, start to finish

“Deploys are slow, so we need microservices.” This invented example shows how
the skills connect.

1. **first-principles** turns the request into an outcome. A merged change should reach users sooner.
2. **analyzing** checks where the time goes. Most of it is tests waiting for one machine.
3. **deciding** compares splitting the tests with splitting the system, and finds what would reverse the choice.
4. **planning** tries the split on one slow test first, because that could end the plan cheaply.
5. **building**, **testing** and **code-review** make the change and check it.
6. **writing**, **presenting** and **talking** explain it to the people who have to agree.
7. **documenting** keeps the new setup usable when the author is away.

Use one skill or several. None of them needs another to work.

## Install everything

In Claude Code, add the plugin.

```text
/plugin install first-principles --marketplace mohitmishra786/first-principles
```

In Codex, use its plugin commands.

```sh
codex plugin marketplace add mohitmishra786/first-principles
codex plugin add first-principles@first-principles
```

For another agent, let the skills CLI detect what you have.

```sh
npx skills add mohitmishra786/first-principles
```

Choose one method per agent. Installing twice loads every skill twice. Then
name the skill you want, because agents often answer without opening one.

```text
Use the first-principles skill. Our deploys are slow. Do we need microservices?
```

If you would rather not name one each time, add this line to the `CLAUDE.md` or
`AGENTS.md` file in your project. It is optional, because it changes how the
agent treats every request there.

```text
Before answering, check whether an installed first-principles skill fits the request. If one fits, open it first, even when the question looks short.
```

In our tests this took Claude Sonnet from opening the intended skill for 4 of 62
requests to 25 of 31. It opened nothing for 20 everyday requests such as a
translation or a unit conversion.

## Install one skill in a project

From the project where you want to use the skill, run the following
with a security-patched Node.js release (22.20 or newer) and npm.
Check for an existing copy before installing.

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

## Catalog

Open the worked example first and predict what changes in the second case.
Each decision guide explains when the rule applies and where it breaks.

### Think and decide

Work out what is true and what to do about it.

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles](skills/foundations/reasoning/first-principles/SKILL.md) | [Question a requested solution](skills/foundations/reasoning/first-principles/examples/guide.md) · [Decision guide](skills/foundations/reasoning/first-principles/references/decisions.md) | Deploys are slow. Do we really need microservices? |
| [first-principles-thinking](skills/foundations/reasoning/first-principles-thinking/SKILL.md) | [Test necessity](skills/foundations/reasoning/first-principles-thinking/examples/guide.md) · [Decision guide](skills/foundations/reasoning/first-principles-thinking/references/decisions.md) | Do four interviews really require four interviewers? |
| [first-principles-research](skills/foundations/research/first-principles-research/SKILL.md) | [Reconcile conflicting sources](skills/foundations/research/first-principles-research/examples/guide.md) · [Decision guide](skills/foundations/research/first-principles-research/references/decisions.md) | Two reports quote the same draft. How many observations do I have? |
| [first-principles-analyzing](skills/foundations/research/first-principles-analyzing/SKILL.md) | [Split a misleading total](skills/foundations/research/first-principles-analyzing/examples/guide.md) · [Decision guide](skills/foundations/research/first-principles-analyzing/references/decisions.md) | Team B solves more tickets. Should everyone copy them? |
| [first-principles-deciding](skills/foundations/decisions/first-principles-deciding/SKILL.md) | [Find the flip point](skills/foundations/decisions/first-principles-deciding/examples/guide.md) · [Decision guide](skills/foundations/decisions/first-principles-deciding/references/decisions.md) | Should we rent this or buy it? |
| [first-principles-planning](skills/foundations/decisions/first-principles-planning/SKILL.md) | [Test the risky belief first](skills/foundations/decisions/first-principles-planning/examples/guide.md) · [Decision guide](skills/foundations/decisions/first-principles-planning/references/decisions.md) | Plan our data move so a bad surprise comes early. |
| [first-principles-learning](skills/foundations/learning/first-principles-learning/SKILL.md) | [Teach for transfer](skills/foundations/learning/first-principles-learning/examples/guide.md) · [Decision guide](skills/foundations/learning/first-principles-learning/references/decisions.md) | Teach me to combine rates, then check me in a new setting. |

### Explain and agree

Get an idea from your head into someone else's.

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-writing](skills/communication/writing/first-principles-writing/SKILL.md) | [Shorten without losing a fact](skills/communication/writing/first-principles-writing/examples/guide.md) · [Decision guide](skills/communication/writing/first-principles-writing/references/decisions.md) | Cut this update so my manager knows what to do. |
| [first-principles-documenting](skills/communication/writing/first-principles-documenting/SKILL.md) | [Catch a page that went stale](skills/communication/writing/first-principles-documenting/examples/guide.md) · [Decision guide](skills/communication/writing/first-principles-documenting/references/decisions.md) | Write a setup guide that still works next year. |
| [first-principles-presenting](skills/communication/speaking/first-principles-presenting/SKILL.md) | [Cut a talk to its argument](skills/communication/speaking/first-principles-presenting/examples/guide.md) · [Decision guide](skills/communication/speaking/first-principles-presenting/references/decisions.md) | I have half the time I planned. Which slides go? |
| [first-principles-talking](skills/communication/speaking/first-principles-talking/SKILL.md) | [Find the better trade](skills/communication/speaking/first-principles-talking/examples/guide.md) · [Decision guide](skills/communication/speaking/first-principles-talking/references/decisions.md) | How do I raise this with my colleague? |

### Read and build software

Understand code, then design and make things that hold up.

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-code-reading](skills/engineering/comprehension/first-principles-code-reading/SKILL.md) | [Trace a single routine](skills/engineering/comprehension/first-principles-code-reading/examples/guide.md) · [Decision guide](skills/engineering/comprehension/first-principles-code-reading/references/decisions.md) | Which readings reach the probe before the loop returns? |
| [first-principles-codebase-understanding](skills/engineering/comprehension/first-principles-codebase-understanding/SKILL.md) | [Follow a request across modules](skills/engineering/comprehension/first-principles-codebase-understanding/examples/guide.md) · [Decision guide](skills/engineering/comprehension/first-principles-codebase-understanding/references/decisions.md) | Where does an accepted order actually get stored? |
| [first-principles-reading-c](skills/engineering/languages/first-principles-reading-c/SKILL.md) | [Trace a swap](skills/engineering/languages/first-principles-reading-c/examples/trace.md) · [Decision guide](skills/engineering/languages/first-principles-reading-c/references/decisions.md) | What happens when both swap arguments point to the same integer? |
| [first-principles-reading-rust](skills/engineering/languages/first-principles-reading-rust/SKILL.md) | [Move a print across a mutation](skills/engineering/languages/first-principles-reading-rust/examples/trace.md) · [Decision guide](skills/engineering/languages/first-principles-reading-rust/references/decisions.md) | Why does moving a print below push_str prevent compilation? |
| [first-principles-technical-research](skills/engineering/research/first-principles-technical-research/SKILL.md) | [Evaluate a cache claim](skills/engineering/research/first-principles-technical-research/examples/decision.md) · [Decision guide](skills/engineering/research/first-principles-technical-research/references/decisions.md) | Can this cache hit rate deliver the speedup we were promised? |
| [first-principles-system-design](skills/engineering/design/first-principles-system-design/SKILL.md) | [Size for recovery](skills/engineering/design/first-principles-system-design/examples/guide.md) · [Decision guide](skills/engineering/design/first-principles-system-design/references/decisions.md) | How many connections clear this backlog in time? |
| [first-principles-data-modeling](skills/engineering/design/first-principles-data-modeling/SKILL.md) | [Remove impossible states](skills/engineering/design/first-principles-data-modeling/examples/guide.md) · [Decision guide](skills/engineering/design/first-principles-data-modeling/references/decisions.md) | This order is shipped and unpaid. How is that possible? |
| [first-principles-api-design](skills/engineering/design/first-principles-api-design/SKILL.md) | [Judge a breaking change](skills/engineering/design/first-principles-api-design/examples/guide.md) · [Decision guide](skills/engineering/design/first-principles-api-design/references/decisions.md) | Is adding a new response value safe for old callers? |
| [first-principles-algorithms](skills/engineering/design/first-principles-algorithms/SKILL.md) | [Keep only what can still win](skills/engineering/design/first-principles-algorithms/examples/guide.md) · [Decision guide](skills/engineering/design/first-principles-algorithms/references/decisions.md) | What is the least work any solution must do? |
| [first-principles-building](skills/engineering/construction/first-principles-building/SKILL.md) | [Reject a full queue without losing jobs](skills/engineering/construction/first-principles-building/examples/contract.md) · [Decision guide](skills/engineering/construction/first-principles-building/references/decisions.md) | Build a queue for three jobs that rejects overflow without losing accepted jobs. |

### Check and improve software

Find what is wrong, slow or unsafe.

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-debugging](skills/engineering/diagnostics/first-principles-debugging/SKILL.md) | [Isolate a state leak](skills/engineering/diagnostics/first-principles-debugging/examples/guide.md) · [Decision guide](skills/engineering/diagnostics/first-principles-debugging/references/decisions.md) | Why do separate tickets share one list of tags? |
| [first-principles-testing](skills/engineering/quality/first-principles-testing/SKILL.md) | [Find mistakes the tests miss](skills/engineering/quality/first-principles-testing/examples/guide.md) · [Decision guide](skills/engineering/quality/first-principles-testing/references/decisions.md) | Every line is covered. Would these tests notice a bug? |
| [first-principles-code-review](skills/engineering/quality/first-principles-code-review/SKILL.md) | [Review a behavioral regression](skills/engineering/quality/first-principles-code-review/examples/guide.md) · [Decision guide](skills/engineering/quality/first-principles-code-review/references/decisions.md) | Can this new default turn a request for zero rows into a full page? |
| [first-principles-optimization](skills/engineering/diagnostics/first-principles-optimization/SKILL.md) | [Measure a lookup change](skills/engineering/diagnostics/first-principles-optimization/examples/guide.md) · [Decision guide](skills/engineering/diagnostics/first-principles-optimization/references/decisions.md) | Is indexing worthwhile if each request contains only one lookup? |
| [first-principles-security](skills/engineering/quality/first-principles-security/SKILL.md) | [Close another customer's invoice](skills/engineering/quality/first-principles-security/examples/guide.md) · [Decision guide](skills/engineering/quality/first-principles-security/references/decisions.md) | Can a signed-in user open someone else's record? |

### Low-level and distributed systems

Reason about what the machine, the kernel and the network promise.

| Skill | Example | Try asking |
| --- | --- | --- |
| [first-principles-memory](skills/systems/machine/first-principles-memory/SKILL.md) | [Count the blocks that move](skills/systems/machine/first-principles-memory/examples/guide.md) · [Decision guide](skills/systems/machine/first-principles-memory/references/decisions.md) | Why is this loop slow only for large grids? |
| [first-principles-concurrency](skills/systems/machine/first-principles-concurrency/SKILL.md) | [Find the order that breaks a rule](skills/systems/machine/first-principles-concurrency/examples/guide.md) · [Decision guide](skills/systems/machine/first-principles-concurrency/references/decisions.md) | Can both withdrawals pass the balance check? |
| [first-principles-systems-programming](skills/systems/machine/first-principles-systems-programming/SKILL.md) | [Read a whole message](skills/systems/machine/first-principles-systems-programming/examples/guide.md) · [Decision guide](skills/systems/machine/first-principles-systems-programming/references/decisions.md) | Why does my pipe reader never see the end? |
| [first-principles-durability](skills/systems/failure/first-principles-durability/SKILL.md) | [Stop a save at every step](skills/systems/failure/first-principles-durability/examples/guide.md) · [Decision guide](skills/systems/failure/first-principles-durability/references/decisions.md) | What is left if the power fails during this write? |
| [first-principles-distributed-systems](skills/systems/failure/first-principles-distributed-systems/SKILL.md) | [Handle a missing answer](skills/systems/failure/first-principles-distributed-systems/examples/guide.md) · [Decision guide](skills/systems/failure/first-principles-distributed-systems/references/decisions.md) | The payment timed out. Is it safe to retry? |

## What makes a lesson belong here

* It makes the reader take a useful step that is easy to skip.
* It has a second case in which the obvious answer is wrong, and code or a check that shows it.
* It teaches a relation that lasts. Speeds, prices and limits change, so the lesson shows how to measure them on your own system.
* It says when not to use it.

Numbers in the examples are invented and small enough to check on paper.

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

## What has been tested?

There are 31 independently installable skills and 372 evaluation prompts.
The strict suite runs every example in a separate copy, tries inputs that the
lesson does not show and replaces parts of the examples with plausible wrong
versions to confirm that the checks notice. These are tests of the material.
They do not show that an agent gives better answers.

We also ran small trials in real agent sessions, graded blind by a different
company's model. On harder problems, tested only with
version 1.0.0, Claude Sonnet gave somewhat more useful answers with a skill than
without. On short questions there was no clear gain, even with version 1.1.0. The
smaller Claude Haiku did not benefit. Version 1.0.0 made most of its answers too
long. Version 1.1.0 reduced that from 26 of 31 to 16, against 10 without a skill.
Agents rarely open a skill unless you name it or add
the line above. The [verification record](STATUS.md) has every result, including
the ones that went against us. The [manual comparison guide](evals/README.md)
explains how to run your own.

The [compatibility and context report](COMPATIBILITY.md) distinguishes tested
installation paths from runtime support. The [audit](AUDIT.md) explains
which errors each skill is designed to catch.

## Frequently asked questions

**Do I need all of them?** No. Start with `first-principles`, or with the row
in the table above that matches your problem. Each installed skill adds a short
description to the agent's context.

**Which lesson should I use for slow code?** If the result is wrong, start
with debugging. If it is correct and too slow, measure it with optimization.
For a claim about a technology you have yet to adopt, use technical research.

**Concurrency or distributed systems?** Use concurrency when the parties share
memory or a database. Use distributed systems when a message between them can
be lost.

**Will these skills improve every answer?** No. A strong model already handles
many ordinary questions well. See the [evaluation record](STATUS.md) before
relying on a benefit.

## Troubleshooting

**Git reports that it cannot find the repository.** Check the URL and your
connection to GitHub. No account or token is needed to read it.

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
