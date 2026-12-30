## What changes for the reader?

Describe one decision, failure or editorial fix. Link the issue if available.
Do not include credentials, private code, raw trial records, evaluation keys or
evaluation answers. Route sensitive findings through `SECURITY.md` instead.

## Evidence

- Failure or starting point: the smallest example, previous result and
  corrected result, or the misstatement and link for an editorial fix.
- Rule or source: the domain rule or versioned source that supports the change.
- Lesson changes: the contrasting input, transfer case and a request where the
  skill should stay inactive.
- Failed alternative and uncertainty: what plausible wrong answer the check
  rejects and what the evidence cannot establish.
- Nontechnical or AI-assisted material: separate mechanically checked facts
  from human interpretation, and list AI-assisted claims, code or references
  for reviewers to check.

## Verification

List commands and outcomes, including skipped checks and missing toolchains.

- [ ] `python3 tools/check.py --all --strict` (CI job `check`). For a typo or
      editorial fix, its `layout + catalog` result is the relevant
      documentation check; do not add evaluation cases.
- [ ] `python3 tools/check.py --skill NAME` for a changed skill.
- [ ] `python3 tools/discovery.py --skill NAME`, and `--matrix` when
      installation, packaging or client copies change (CI job
      `CLI installation (npm)`).
- [ ] For scoring changes: `python3 -m unittest discover -s tools` and how
      historical comparability is preserved or labeled.
- [ ] For dependency changes: use case, license check, provenance and pin,
      update path and removal plan.

## Scope and limits

Note context cost when instructions or resources change, compatibility or
migration effects (name or path changes need a migration note), the changelog
entry under Unreleased, and any remaining uncertainty. Exclude private cases,
raw responses, credentials and sensitive reports.
