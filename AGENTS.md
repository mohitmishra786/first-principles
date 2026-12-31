# Working on First Principles

Check Git state and local instructions first. Preserve unrelated edits.
Finish one leaf before starting another. Write a prompt, contrasting case,
transfer and near miss with scoring criteria outside the leaf. Confirm the
starting failure. Implement a minimal explanation and runnable check. Trace
the result, test an isolated copy, review a plausible wrong answer and add
a regression for the cause. Update the catalog and evidence, then run
`python3 tools/check.py --all --strict`. Record skips and the next check.

Teach relations that last. Keep figures measured on a machine or tied to a
price, date or version out of SKILL.md, and label invented numbers.

Keep installed leaves self-contained. Never commit trial data or credentials.
Keep local tests, CLI discovery, hosted CI and independent model outcomes
distinct. See [contributing](CONTRIBUTING.md) for conventions.

For an installable change run `python3 tools/discovery.py --skill NAME`
separately. Check that the copied leaf contains only intentional examples
and support files. Keep [progress](PROGRESS.md) current with the revision,
test outcomes, limitations and exact resumption action. Keep host-specific
setup and review responses outside version control. Never infer model
activation from a package listing.

## Main development workflow

This direct-to-main workflow applies to the repository owner. Other
contributors work on a focused branch and open a pull request as described
in [contributing](CONTRIBUTING.md); they must not push to main, change
repository permissions or branch policy, or reuse the owner's identity.

Fetch and inspect origin/main before starting. Work directly on main and
preserve unrelated edits and historical branches. Use small verified commits
and ordinary fast-forward pushes. Never force a push or bypass protections.
Verify the exact remote revision and Actions result. The repository is public,
so treat every commit, issue and log as readable by anyone. Main requires the
four hosted checks on pull requests. The owner's direct push is the only exception.
When acting for the repository owner, use the owner's configured identity
without attribution trailers; unrelated contributors use their own identity.
Preserve the MIT license. Do not create a release or change visibility without the owner's approval. If the remote advances, inspect the new
commits and integrate without overwriting work.

Before an edit record a failing check or observable acceptance criterion.
Test one coherent change at a time. Give cases independent context and
retain stable IDs. When a skill changes verify its isolated installation,
run focused checks, then the accumulated strict suite. Update PROGRESS.md
with the next unverified action. Distinguish packaged examples, public
prompts, unseen trials, model judgments and independent human ratings.
