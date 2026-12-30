# Contributing

Extend an existing leaf when it already handles the user's decision. Propose
a separate skill only with an example where that approach fails and a clear
routing boundary. Cross-link related work in the catalog. Avoid duplicating
a leaf under multiple subjects.

1. Write a failing case first. In `evals/<name>/` use the twelve stable
   IDs in tools/check.py. Match the [rubric table](evals/first-principles-thinking/rubric.md)
   with one row per prompt. Explain full credit, an alternative, a critical
   failure and why the case matters. Avoid literal pipe characters in cells. Use the
   [shared anchors](evals/README.md). For revisions preserve old cases and
   add a focused regression in tools. Record the starting result or the
   absence of an independent baseline.
2. Work on one `skills/<domain>/<family>/<name>/SKILL.md` at a time.
   Include a trigger, exclusions, relevant inputs, mechanism, output, check
   and stopping rule. Keep a worked Markdown example and its runnable
   sources under examples/. Add a concise references/decisions.md with
   primary evidence, limits and a transfer exercise. Use examples/experiment.py
   for a second runnable check or register an equivalent compiler case. Link every example from SKILL.md using ordinary
   inline relative paths without fragments or spaces. Keep supporting files
   in the leaf, with external sources for optional verification. No symlinks,
   category skills, templates or evaluation keys in the installation.
3. Register a fixed check in tools/check.py and link the leaf by name from
   README.md. For a Python demo, add its suffix to SCENARIOS and put
   acceptance assertions in `tools/scenarios/<suffix>.py`. The harness first
   runs examples/demo.py inside a copy of the leaf, then copies your test
   alongside it. Never import a sibling skill. Use a dedicated runner for
   a compiler or a different verification mechanism. Check meaningful outputs and a transfer case. Never execute
   commands from case data. Break a disposable copy to verify detection.
   Run `python3 tools/check.py --skill NAME` then `python3 tools/check.py --all --strict`.
   Review an attractive wrong explanation and an irrelevant request. Correct
   the mechanism, example or test that let an error through. Record commands,
   outcomes and uncertainty in [status](STATUS.md). Keep raw logs local.
4. Run `python3 tools/discovery.py --skill NAME` to compare discovery
   with the catalog and verify the installed copy. Use the pinned CLI
   1.12.2 on PATH or Node.js and npm via npx. See [CLI discovery rules](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md).
   Use fresh sessions for claims about answer quality.

## What each check catches

Each row was tested by adding one fault to a disposable copy.

| Fault | Detector | Failure signal |
| --- | --- | --- |
| Deleted example or broken relative link, including `.github` templates | `check`, layout + catalog | broken documentation link |
| Link to a missing file or heading on this repository's main branch | `check`, layout + catalog | broken documentation link, missing heading |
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

## Report an incorrect explanation

Give the leaf path, revision, smallest input, expected and actual behavior,
reproduction command, relevant versions and a source or observation that would
resolve the disagreement. Flag any incorrect decision the explanation could
cause. Remove private code, identifying details and credentials. Send the
report privately to the maintainer while the repository is private.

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
reviewer notes outside the leaf. A package resource must be directly linked
from its instructions. Keep executable checks in trusted source files. Add
a file type to the validator only after checking its behavior in copied
and installed examples. Use `python3 tools/discovery.py --matrix` for
multi-client copies. The optional `--github` comparison requires authenticated
read access and a checkout matching remote main.
