# Contributing

Extend an existing leaf when it already handles the user's decision. Propose
a separate skill only with an example where that approach fails and a clear
routing boundary. Cross-link related work in the catalog. Avoid duplicating
a leaf under multiple subjects.

1. Write a failing case first. In `evals/<name>/` give cases.json four stable
   prompt IDs (normal, tricky, transfer and near-miss). In rubric.md use each
   ID in bold and state expected observations and critical errors. Use the
   [shared anchors](evals/README.md). For revisions preserve old cases and
   add a focused regression in tools. Record the starting result or the
   absence of an independent baseline.
2. Work on one `skills/<domain>/<family>/<name>/SKILL.md` at a time.
   Include a trigger, exclusions, relevant inputs, mechanism, output, check
   and stopping rule. Keep a worked Markdown example and its runnable
   sources under examples/. Link every example from SKILL.md using ordinary
   inline relative paths without fragments or spaces. Keep supporting files
   in the leaf, with external sources for optional verification. No symlinks,
   category skills, templates or evaluation keys in the installation.
3. Register a fixed check in tools/check.py and link the leaf by name from
   README.md. Check meaningful outputs and a transfer case. Never execute
   commands from case data. Break a disposable copy to verify detection.
   Run `python3 tools/check.py --skill NAME` then `python3 tools/check.py --all --strict`.
   Review an attractive wrong explanation and an irrelevant request. Correct
   the mechanism, example or test that let an error through. Record commands,
   outcomes and uncertainty in [status](STATUS.md). Keep raw logs local.
4. Check discovery separately with `npx skills add . --list` and compare
   the catalog. See [CLI discovery rules](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md).
   Use fresh sessions for claims about answer quality.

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
