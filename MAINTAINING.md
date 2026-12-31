# Maintaining First Principles

This guide covers reviewer triage, corrections, retirement and versioning.
The [contribution guide](CONTRIBUTING.md) defines the four contribution paths,
[roles and authority](CONTRIBUTING.md), [evidence for acceptance](CONTRIBUTING.md)
and [proportional review](CONTRIBUTING.md). The owner's direct workflow is in
[AGENTS.md](AGENTS.md). The repository documents one owner, Mohit Mishra
(@mohitmishra786); no other maintainers, delegated reviewers or automatic
reviewers are configured.

## Triage

Ask for missing evidence in the existing thread. Do not guess a result or ask
for proprietary code, real credentials or raw evaluation answers; ask for an
invented minimal case. Never create test issues, labels or notifications to
exercise this process.

| Situation | First check | Decision and next action |
| --- | --- | --- |
| Incorrect result | Reproduce the smallest example at the reported revision and name the wrong decision. | Confirm with a failing case and regression, or correct the claim. If evidence is missing, ask for it. Route sensitive reproductions through [SECURITY.md](SECURITY.md). |
| Missing context | Compare the report with the fields in the issue form or PR template. | Ask for the missing command, versions, input, expected and actual result, or scope. Do not fill gaps by assumption. |
| Duplicate proposal | Search existing skills, guides, issues and [roadmap](ROADMAP.md) priorities. | Link the nearest discussion or skill and apply the proposal decision in the [contribution guide](CONTRIBUTING.md). Do not open a parallel route. |
| Unverified claim | Separate model output or assertion from a runnable check, versioned source or human rating. | Treat it as a hypothesis until reproduced or sourced. Keep effectiveness claims open in [STATUS.md](STATUS.md); do not count a model's agreement as confirmation. |
| Reference disappeared | Check the cited version or date and look for the publisher record or another accessible primary source. | Replace it with an accessible versioned source or flag the uncertainty and correct dependent claims. A dead link is not evidence. |
| Conduct report | Read only what is needed and route privately as [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) describes. | The owner handles it privately, limits disclosure and uses GitHub reporting tools when the report concerns the owner. |
| Security or credential report | Stop public discussion and follow [SECURITY.md](SECURITY.md) immediately. | The owner handles it privately. For an exposed credential, notify its owner to revoke or rotate it and coordinate any history cleanup privately. Never quote the secret. |

## Corrections and retirement

Use observed evidence: a reproducible wrong result, a disappeared or changed
source, an evaluation regression, or demonstrated overlap or misrouting on
fresh matched tasks. Preserve git history, old case IDs and prior evaluation
records; never delete an unfavorable result. Changes follow
[proportional review](CONTRIBUTING.md) and are recorded under Unreleased in
[CHANGELOG.md](CHANGELOG.md). Only the owner approves retirement or a breaking
evaluation change.

| Action | When | Record and next action |
| --- | --- | --- |
| Flag | A claim is doubtful, a reference is unavailable or evidence is incomplete, and no verified fix exists yet. | Mark the uncertainty with the revision in [STATUS.md](STATUS.md) or the issue, say what evidence is missing and keep the claim out of conclusions. |
| Fix | A reproducible example shows the rule, example or code is wrong. | Make the smallest correction with a regression, update affected docs and update the published record if a claim changed. Keep the prior result with a note explaining the correction. |
| Link replacement | Another skill, guide or source supersedes the claim while the old route remains useful. | Add a "Superseded by" link and a migration note; update catalog and README links. |
| Deprecate | Observed overlap, repeated critical errors, unnecessary activation or excess work makes a skill harmful or redundant, but removing it would disrupt existing installs. | Keep the leaf installable; mark it deprecated in its instructions and README, link the replacement and add a migration note. Record old and new names or paths, and tell readers to update `skills-lock.json` and reinstall. |
| Retire | The same evidence persists after deprecation or replacement, or installation cannot be maintained safely. | Owner approval is required. Remove the skill from the active catalog, checks and install list; record its final revision, prior evaluation results and migration note. Git history preserves the files. |

For a name or path change, keep a migration note in the changelog and README
that maps the old skill name and path to the new one, and keep old evaluation
cases linked to the new location so prior comparisons remain traceable.

## Versioning

The collection contains code, skill instructions and evaluation rubrics. Keep
changes under `## Unreleased` in [CHANGELOG.md](CHANGELOG.md). The mapping below
applies from 1.0.0. The owner approves releases and license changes. Do not create a
tag or publish without that approval.

To release, move the Unreleased entries under a heading such as
`## 1.1.0 (2027-01-31)`, and set
the same `version` in `.claude-plugin/plugin.json`. The checker compares the two.
Merge that change, wait for the checks on main, then tag that commit `vX.Y.Z`.
Plugin clients offer an update when the version changes, so a merge alone may
not reach people who installed the plugin.

| Class | Examples | Effect on the version | Required record |
| --- | --- | --- | --- |
| Editorial fix | Typo, broken link or wording that does not change a rule, decision or output. | Patch | A line under Unreleased when reader-visible. |
| New compatible behavior | New skill or optional guide, added example or check, compatible evaluation case, or tool improvement preserving existing invocations and data. | Minor | Evidence and checks in the pull request; Unreleased entries under the matching section. |
| Changed invocation | Renamed or moved skill, changed trigger or routing description, changed install path, CLI flag or tool interface. | Major, or minor only if the old invocation remains supported and tested. | Migration note mapping the old name, path or invocation to the new one; update README, catalog and tests. |
| Breaking evaluation change | Changed case IDs or schema, changed scoring scale or anchor meaning, scoring logic that makes old and new results incomparable, or removed or renamed rubric fields. | Major | Preserve the old format and results, label the new cohort explicitly, update [evals/README.md](evals/README.md), and never mix scores across the break. |

## Open owner decisions

These are proposals, not changes made in the process review:

* Whether to enable GitHub private vulnerability reporting; [SECURITY.md](SECURITY.md)
  already uses that form if the repository offers it.
* Whether to name additional reviewers or maintainers, or add CODEOWNERS and
  automatic reviewer assignment; none are configured today.
* Whether to use labels or automatic triage and notification rules; the issue
  forms request no labels, and no tracker automation was changed.
