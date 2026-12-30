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
   in the leaf, with external sources for optional verification. Copy the root
   LICENSE unchanged into the leaf for standalone installs. No symlinks,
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
reviewer notes outside the leaf. Link each teaching resource directly
from the skill instructions. Keep hidden files outside the leaf and executable
checks in trusted source files. Add a file type to the validator only after checking its behavior in copied
and installed examples. Use `python3 tools/discovery.py --matrix` for
multi-client copies. The optional `--github` comparison requires authenticated
read access and a checkout matching remote main.
