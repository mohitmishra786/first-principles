# Main development record

The [initial main run](https://github.com/mohitmishra786/first-principles/actions/runs/51993161617)
passed after the fast-forward from 07f856b to 813da5d. The historical
branches remain intact. See [audit](AUDIT.md) for starting deficiencies.

Each entry below is committed after strict verification. For the exact
checkpoint use `git log -1 -- PROGRESS.md`, then compare with
`git ls-remote origin refs/heads/main` and `gh run list --branch main`.
All leaf changes also require a focused isolated example and CLI copy.

Outstanding evidence — the Codex CLI reports a ChatGPT login but generation
returns HTTP 401 and refresh fails. No confirmed effectiveness measurements.

Next action — separate evaluation cohorts and add isolation checks.

- [x] Fast-forward and verify main, baseline 41 passes. Audit and workflow.
