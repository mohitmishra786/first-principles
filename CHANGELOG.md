# Changelog

## Unreleased

### Lessons

* Added 13 independently installable skills with worked examples for reasoning, research, learning and software engineering.
* Added decision guides, primary references and experiments for all 13 skills.
* Corrected the evidence ledger, which kept a figure after a correction moved it to another unit.
* Corrected the capacity model, which reported zero recovery time for an overloaded pool with an empty queue.
* Replaced a C overflow request that passed even without the overflow check.
* Explained how a destructor extends a Rust borrow and how a gated notice can be lost after a crash.
* Added a repair to the lost-update experiment and checked it under every modeled schedule.
* Corrected the scheduling lesson to show how two reviewers with different qualifications can still meet the same deadline.

### Verification

* Expanded the public evaluation set from 52 to 156 prompts, with individual rubrics and separate candidate archives.
* Separated results by model, settings and revision. Reports now identify the trials behind each count.
* Added checks for isolated examples, compiler diagnostics, installation contents and duplicate prompts.
* Added regressions that replace five experiments and one C check with plausible wrong versions.
* Separated the offline suite and CLI installation into independent GitHub Actions jobs.
* The checker honors `CC`, validates links in templates and to this repository, and rejects skipped or missing regression tests in strict mode.
* Added CI legs for the documented minimum and current toolchains, a workflow policy and an optional web link check.

### Project

* Adopted the MIT license for the original code and documentation.
* Added learning paths, installation instructions, community guidelines and reporting templates.
* Made the repository public and updated the instructions that assumed private access.
* Documented contribution paths, contributor branches and pull requests alongside the owner workflow, roles and authority, lesson proposal decisions, acceptance evidence, proportional review, triage, correction and retirement, and versioning.

See the [verification record](STATUS.md) for measured results and open questions.
