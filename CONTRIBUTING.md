# Contributing

Start with the path that matches what you have. Remove credentials, private
code, personal data, raw trial records, evaluation keys and evaluation answers
before posting. Use invented examples; never include a secret in an issue,
pull request, commit, screenshot or log.

| Goal | Start with | Evidence to include | Decides |
| --- | --- | --- | --- |
| Correct a technical explanation | "Report an error" issue form, or the section below | Leaf path, revision, smallest input, expected and actual result, command and versions, source or observation that resolves it, consequence for a decision | Reviewer reproduces; owner approves the fix |
| Suggest a lesson | "Suggest a lesson or improvement" form, then Lesson proposals below | Concrete task, demand or error cost, nearest skill, counterexample, verification method, exclusion | Reviewer checks evidence; owner decides extend, guide, distinct skill, decline or defer |
| Propose a tool or process change | This guide and Proportional review below | Failing case or acceptance criterion, focused check, full strict suite; install, scoring or dependency items when they apply | Reviewer verifies; owner approves merge |
| Report a sensitive finding | [SECURITY.md](SECURITY.md) | Affected skill or tool, revision, impact, environment, smallest safe reproduction with invented data; no secrets | Owner handles it privately |

Conduct reports go privately through [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
The owner's direct-to-main workflow is in [AGENTS.md](AGENTS.md). Other
contributors use a branch and pull request as described below. Reviewer
triage, corrections, retirement and versioning are in
[MAINTAINING.md](MAINTAINING.md).

## Report an incorrect explanation

Give the leaf path, revision, smallest input, expected and actual behavior,
reproduction command, relevant versions and a source or observation that would
resolve the disagreement. Flag any incorrect decision the explanation could
cause. Open an issue with the "Report an error" form, or include the same
evidence in a pull request. Remove private code, identifying details and
credentials. If the finding concerns exposed credentials, unexpected file
access, unsafe commands, untrusted dependencies or copied sensitive files,
follow [SECURITY.md](SECURITY.md) instead of opening an issue.

## Lesson proposals

Open a "Suggest a lesson or improvement" issue before drafting a skill. The
issue form collects the six inputs below. A proposal is ready to decide when
it has:

| Input | What to show |
| --- | --- |
| Concrete task | One request with a decision and the consequence of a wrong answer. |
| Demand or error cost | Evidence of repeated independent requests or incidents, or a concrete costly failure. Say when it is only a hypothetical; a single hypothetical is not demand yet. |
| Nearest competing skill | The closest existing skill, guide or example, and where it stops helping. |
| Counterexample | A realistic input where the nearest skill gives a wrong or incomplete answer, or no current skill applies. |
| Verification method | A practical check: runnable input, command and expected result; for judgment, mechanically checkable facts plus human review criteria. |
| Exclusion | An adjacent request that should stay inactive or route to another skill. |

Decide the outcome explicitly:

| Decision | Choose when | Next action |
| --- | --- | --- |
| Extend a lesson | The decision procedure and trigger match an existing leaf; the example, boundary or check belongs there. | Patch that leaf, preserve existing case IDs and add the example or regression under Proportional review. |
| Add an optional guide | The decision and trigger match, but the detail would burden every activation or only some users need it. | Add a linked `references/` or example resource, measure context cost and keep the main trigger unchanged. |
| Introduce a distinct skill | A different decision procedure and trigger are needed; the counterexample shows the nearest skill fails; demand or error cost and verification are evidenced. | Complete Evidence for acceptance, 12 evaluation cases, catalog and check registration, and isolated installation. Choose one domain and family for the decision, not the caller's language; use foundations only when another domain demonstrates transfer. Cross-link related work in the catalog. |
| Decline | The rule is already covered, demand or error cost is absent, or verification cannot be stated. | Link the existing skill or source and close with the reason. |
| Defer | The proposal is plausible, but demand, counterexample, verification or an open effectiveness answer is missing. | Record what would reopen it; keep a roadmap note if strategic; do not draft a skill yet. |

### Worked examples

These are illustrative proposals, not recorded user demand.

| Input | Example 1: setup cost at two lookups | Example 2: two writers read one balance |
| --- | --- | --- |
| Concrete task | Should a request with two lookups build a set? | Can two writers both commit after reading the same balance? |
| Demand or error cost | Repeated questions about indexing with few lookups; a wrong default adds latency. | Assume repeated incidents or a concrete costly wrong-commit failure. Without that evidence, defer. |
| Nearest competing skill | `first-principles-optimization`, which measures setup cost against repeated lookups and already covers 400 misses and one front hit. | `first-principles-codebase-understanding` for tracing writes and `first-principles-system-design` for recovery capacity. |
| Counterexample | A two-lookup request where building the set does not pay for itself; run the existing experiment on that input. | Controlled histories at two isolation levels where one allows both commits and one rejects a writer. |
| Verification method | Existing `demo.py` or `experiment.py` plus the two-lookup input, with an acceptance assertion for the measured decision. | Deterministic local history with expected commit, abort and visibility results, plus a reopen-log contrast. |
| Exclusion | Bulk lookup batches where indexing wins, and cache hit-rate claims that belong to technical research. | Crash recovery in system design and request tracing in codebase understanding. |
| Outcome | **Extend** `first-principles-optimization` with the boundary if the check confirms it; do not add a separate caching skill. | **Defer** today: demand is not yet recorded and the effectiveness question in STATUS.md is open. After that evidence exists, evaluate as a distinct skill rather than an extension. |

## Branch and pull request workflow

The owner may commit directly to `main` under [AGENTS.md](AGENTS.md). Other
contributors, and anyone preparing a proposal, start from current `origin/main`
on a focused branch:

```sh
git fetch origin
git switch -c <branch> origin/main
```

Use your own Git author name, email and GitHub account. Do not reuse the
owner's identity or commit as the owner. Keep one coherent change per branch,
stage explicit paths and do not include ignored `.runs/`, `.local-cases/`,
`.agents/`, `skills-lock.json` or temporary and secret files. Push the branch
to your fork or to `origin` if you have write access, open a pull request
against `main`, and fill in the repository template. If `origin/main` advances,
merge it into your branch and rerun the affected checks; never force push.
Contributors do not push to `main`, approve their own merge or change
permissions, branch protection, auto-merge or notification settings.

## Roles and authority

| Role | Who | Submits | Verifies | Approves |
| --- | --- | --- | --- | --- |
| Contributor | Anyone reporting or proposing a change; uses their own identity | Issue, branch and pull request with evidence | Responds to findings and reruns focused checks | Nothing; does not merge or change settings |
| Reviewer | Owner, or a reviewer the owner explicitly asks to review a pull request; no other reviewer is configured today | Review comments and requests for evidence | Reproduces the failure, checks scope, tests, evidence, links, references, AI-assisted claims, context cost and comparability | Readiness of the evidence; recommends accept, revise or decline, but does not approve the owner's reserved decisions |
| Owner | Repository owner Mohit Mishra (@mohitmishra786) | May use the direct `main` workflow in AGENTS.md or a pull request | Final check of evidence | Merge to `main`, retirement, releases, license changes, permissions, branch protection and repository settings |

The owner may ask someone to review a pull request, but only the owner
approves merges, retirement, releases, license changes, permissions, branch
protection or repository settings. Contributors must not present themselves
as the owner.

## Evidence for acceptance

A new skill or a behavior-changing skill edit includes the following evidence.
For editorial fixes, follow Proportional review instead.

| Item | What to provide |
| --- | --- |
| Domain rule | The decision rule, where it applies and the boundary where it fails. |
| Versioned source | Standard, specification, paper or documentation with its version or date and a stable link, or a reproducible observation. State what the source does not guarantee. |
| Reproducible example | Small input, command, expected and actual output; runs offline with invented data. |
| Failed alternative | A plausible wrong answer or shortcut and the check that rejects it. |
| Transfer and near miss | A changed setting where the rule still holds, and an adjacent request where the skill should stay inactive or route elsewhere. |
| Explicit uncertainty | What the evidence cannot establish, such as a platform ABI, production workload or model improvement; record missing independent baselines. |
| Context cost | Instruction, description and guide sizes under the tokenizer and version pinned in [COMPATIBILITY.md](COMPATIBILITY.md), and what a client loads on activation. |
| Isolated installation | Checks pass from a copied leaf; run `python3 tools/discovery.py --skill NAME`, and `--matrix` when packaging or client copies change. |

For nontechnical topics, keep two kinds of claims separate:

* **Mechanically checkable facts:** quotations, arithmetic, citation metadata
  and links, dates, versions, commands and outputs. Checks or reviewers verify
  these directly.
* **Human interpretation:** meaning, attribution, tone, relevance or whether a
  judgment is defensible. Name the human reviewer and rubric, record
  disagreement and leave interpretation to a human. A model rating is not an
  independent human rating.

Disclose AI assistance in the pull request and identify the claims, code or
references it produced. Reviewers check every AI-assisted claim, calculation,
quotation and reference against a runnable check or versioned primary source.
Keep model output (candidate answer, generated summary, model rating) separate
from independent evidence (test run, primary source, human rating); a model
agreeing with generated text is not confirmation.

## Proportional review

Review effort follows the change. Reviewers still check evidence, links,
references and AI-assisted claims on every path. Run the commands from the
checkout; strict mode makes missing toolchains failures. GitHub Actions runs
the `check` job for the strict suite and the `CLI installation (npm)` job for
the npm matrix.

| Change | Evidence before | Required checks | Approval |
| --- | --- | --- | --- |
| Typo, link or editorial fix | The broken link or misstatement and the corrected text. | Run the affected command and `python3 tools/check.py --all --strict`; its `layout + catalog` check validates internal documentation links and the catalog. No evaluation cases or install matrix are needed. | Reviewer confirms wording or link; owner merges. |
| Behavior change in a skill, check, evaluator or tool | A failing case or measured acceptance criterion, plus a regression test that fails before the fix. | Focused: `python3 tools/check.py --skill NAME` for a skill, or `python3 -m unittest discover -s tools` for harness code. Then `python3 tools/check.py --all --strict`. | Reviewer reproduces the failure and checks the regression; owner merges. |
| Installable skill change (name, frontmatter, resources, examples, packaging) | The copied leaf contents and why each file is needed. | `python3 tools/check.py --skill NAME`, `python3 tools/discovery.py --skill NAME`, then `python3 tools/check.py --all --strict`. Run `python3 tools/discovery.py --matrix` when packaging, catalog or client copies change. | Reviewer checks isolated copies; owner merges. |
| Scoring or evaluation change (rubrics, anchors, cases, `tools/eval.py`) | Before and after results or a synthetic trial, and whether old and new results remain comparable. | Preserve historical comparability or label the break explicitly. Add or update a regression in `tools/test_eval.py`, run `python3 -m unittest discover -s tools`, then `python3 tools/check.py --all --strict`. | Reviewer checks that old cases, ratings and reports remain readable and comparable; owner approves a breaking change. |
| Dependency or pinned tool change | Use case, license check, provenance, pinned version, update path and removal plan. | Keep the offline suite free of new dependencies where possible. Update pins in `.github/workflows/check.yml` and `tools/discovery.py` together, run `python3 tools/check.py --all --strict` and `python3 tools/discovery.py --matrix`. | Reviewer checks license and provenance; owner approves the addition or a license change. |

## Skill and check changes

Follow these details when adding a skill or changing its evaluation cases or
check. Use the proportional review table above for the required commands.

1. **Write a failing case first.** In `evals/<name>/` use the twelve stable
   IDs in `tools/check.py`. Match the [rubric table](evals/first-principles-thinking/rubric.md)
   with one row per prompt. Explain full credit, an alternative, a critical
   failure and why the case matters. Avoid literal pipe characters in cells.
   Use the [shared anchors](evals/README.md). For revisions preserve old cases
   and add a focused regression in tools. Record the starting result or the
   absence of an independent baseline.
2. **Work on one leaf at a time.** In `skills/<domain>/<family>/<name>/SKILL.md`
   include a trigger, exclusions, relevant inputs, mechanism, output, check
   and stopping rule. Keep a worked Markdown example and its runnable sources
   under `examples/`. Add a concise `references/decisions.md` with primary
   evidence, limits and a transfer exercise. Use `examples/experiment.py` for
   a second runnable check or register an equivalent compiler case. Link every
   example from `SKILL.md` using ordinary inline relative paths without
   fragments or spaces. Keep supporting files in the leaf, with external
   sources for optional verification. Copy the root LICENSE unchanged into the
   leaf for standalone installs. No symlinks, category skills, templates or
   evaluation keys in the installation.
3. **Register a fixed check.** Add it to `tools/check.py` and link the leaf by
   name from `README.md`. Add its folder to `.claude-plugin/plugin.json` in sorted
   order. For a Python demo, add its suffix to `SCENARIOS` and
   put acceptance assertions in `tools/scenarios/<suffix>.py`. The harness
   first runs `examples/demo.py` inside a copy of the leaf, then copies your
   test alongside it. Never import a sibling skill. Use a dedicated runner for
   a compiler or a different verification mechanism. Check meaningful outputs
   and a transfer case. Never execute commands from case data. Break a
   disposable copy to verify detection. Run `python3 tools/check.py --skill NAME`
   then `python3 tools/check.py --all --strict`. Review an attractive wrong
   explanation and an irrelevant request. Correct the mechanism, example or
   test that let an error through. Record commands, outcomes and uncertainty
   in [status](STATUS.md). Keep raw logs local.
4. **Verify discovery separately.** Run `python3 tools/discovery.py --skill NAME`
   to compare discovery with the catalog and verify the installed copy. Use the
   pinned CLI 1.12.2 on `PATH` or Node.js and npm via `npx`; see
   [CLI discovery rules](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md).
   Use fresh sessions for claims about answer quality.

## Teach what lasts

A lesson should still be right after the hardware, prices and versions change.
Teach the relation and show how to find today's value.

| Kind of number | Where it belongs |
| --- | --- |
| Invented and small enough to check on paper | Examples, described as invented |
| Follows from a definition, such as two majorities overlapping | Anywhere, with a check |
| Measured on one machine or day | [DESIGN.md](DESIGN.md) or [STATUS.md](STATUS.md), with date, versions and method |
| A limit, price or default of a product | A link or a command that shows the current value |

`SKILL.md` contains none of the last two. The package check rejects times,
storage sizes, percentages and currency amounts there. It cannot recognize
every such claim, so reviewers still look for them.

## What each check catches

Each row was tested by adding one fault to a disposable copy.

| Fault | Detector | Failure signal |
| --- | --- | --- |
| Deleted example or broken relative link, including `.github` templates | `check`, layout + catalog | broken documentation link |
| Link to a missing file or heading on this repository's main branch | `check`, layout + catalog | broken documentation link, missing heading |
| Closing rule missing from a skill | `check`, package | must contain the closing rule |
| Skill missing from the plugin manifest | `check`, plugin manifest | does not list every skill |
| Time, size, percentage or price in `SKILL.md` | `check`, package | measured figure in the instructions |
| Prompt repeated in another skill | `check`, independent case catalog | duplicate prompt |
| Wrong C output or an unrelated Rust error | `check`, isolated example | expected and actual result |
| Missing compiler, or `CC` naming no executable | `check`, isolated example | need a C17 compiler, CC must name |
| Extra file in a leaf | `check`, package | unexpected file |
| Trial cohorts pooled across settings | `check`, harness regressions | name of the failing test |
| Regression tests deleted or skipped in strict mode | `check`, harness regressions | no regression tests ran, tests skipped |
| Unpinned action, wider token, retained credentials or no timeout | `check`, workflow policy | the workflow and rule |
| Private or generated file committed despite `.gitignore` | `check`, first step | list of tracked paths |
| Example that needs the network | `check`, strict step | failing example |
| Syntax newer than Python 3.11 or Rust 1.58 | `Toolchains` | failing example or test |
| Installed copy differs from its source | `CLI installation (npm)` | copy differs |
| Public web page removed | `Web links`, weekly or manual | missing |

Reproduce the first group with `python3 tools/check.py --all --strict`. List
wrongly tracked files with `git ls-files --cached --ignored --exclude-standard`.
Repeat a toolchain leg with `CC=clang` or `RUSTUP_TOOLCHAIN=1.58.0` before
the same command. Reproduce the installation job with
`python3 tools/discovery.py --matrix`.

The strict suite needs no network. `Toolchains` downloads Python and Rust,
and the installation job downloads the CLI from npm. Retry those two only
when a download step failed. A failed assertion will fail again.
`python3 tools/links.py` requests public pages from the current checkout, so
run it on reviewed text only. It fails for missing pages and for addresses
that are not public HTTPS. It reports redirects, rate limits, consent pages,
blocked requests and outages without failing. A reachable page does not
verify a citation.

## Metadata subset

The [Agent Skills specification](https://agentskills.io/specification) allows
more YAML than this project uses. Write exactly two unindented plain scalar
lines in order, enclosed between lines containing only three hyphens.

```yaml
---
name: first-principles-example
description: Explain a specific behavior and when to investigate it.
---
```

Use unique lowercase ASCII names of 1–64 characters, with digits and single
internal hyphens allowed. Match the directory. For descriptions use a single
sentence or short sentences up to 1,024 characters. Start with an uppercase
ASCII letter, end with a period and use letters, digits, spaces, commas,
periods, parentheses, apostrophes, slashes or hyphens. No extra fields.

## Closing rule

Every `SKILL.md` ends with the same three sentences.

```text
Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
```

Without them, agents tended to add material nobody asked for, and many of the
errors were in those additions. See the [test](STATUS.md#one-closing-rule-tested-on-all-31-skills).

## Beyond engineering

Use `skills/<domain>/<family>/<unique-name>/`. For instance, a writing
skill might belong in writing/editing if its decision turns on preserving a
quotation while cutting prose. Start with an actual passage you have rights
to use, a change that preserves meaning and one that silently changes the
attribution. Check the quotation mechanically and leave interpretation to
a human reviewer. For science/research, define the observation, source,
uncertainty and evidence needed to reverse the conclusion. Keep fixtures
small, offline and safe to redistribute. State which judgments cannot be
automated. Choose foundations only when a contrasting case in another
domain demonstrates the same transferable mechanism.

Keep the public case IDs stable and avoid dependent follow-up prompts.
Never treat a second domain label alone as grounds to duplicate a skill.
Contribute only material you have the right to share under the MIT license.
Preserve attribution and identify any external sources and their terms.

Write cases as independent prompts. Include the code or data needed for a
specific answer unless withholding evidence is the point of the case. Keep
reviewer notes outside the leaf. Link each teaching resource directly
from the skill instructions. Keep hidden files outside the leaf and executable
checks in trusted source files. Add a file type to the validator only after checking its behavior in copied
and installed examples. Use `python3 tools/discovery.py --matrix` for
multi-client copies. The optional `--github` comparison needs network
access and a checkout matching remote main.
