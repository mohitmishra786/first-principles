# Working on First Principles

Check Git state and local instructions first. Preserve unrelated edits.
Finish one leaf before starting another. Write a prompt, contrasting case,
transfer and near miss with scoring criteria outside the leaf. Confirm the
starting failure. Implement a minimal explanation and runnable check. Trace
the result, test an isolated copy, review a plausible wrong answer and add
a regression for the cause. Update the catalog and evidence, then run
`python3 tools/check.py --all --strict`. Record skips and the next check.

Keep installed leaves self-contained. Never commit trial data or credentials.
Keep local tests, CLI discovery, hosted CI and independent model outcomes
distinct. See [contributing](CONTRIBUTING.md) for conventions.

For an installable change run `python3 tools/discovery.py --skill NAME`
separately. Check that the copied leaf contains only intentional examples
and support files. Keep [progress](PROGRESS.md) current with the revision,
test outcomes, limitations and exact resumption action. Keep host-specific
setup and review responses outside version control. Never infer model
activation from a package listing.
