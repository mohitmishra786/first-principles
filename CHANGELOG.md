# Changelog

## Unreleased

## 1.1.0 (2027-01-01)

* Added one closing rule to all 31 skills. The agent replies with what was asked, keeps a doubt that could change the decision, and leaves out the steps, side notes and unchecked claims. In a blind test this made answers shorter and more useful than version 1.0.0 did.
* Documented an optional line for `CLAUDE.md` or `AGENTS.md` that makes agents look for a fitting skill.
* Recorded a [second grading by another model](STATUS.md#second-grading-by-another-model). It found that version 1.0.0 did not help a small model, and that one of our earlier criteria was wrong.
* The checker requires the closing rule in every skill.

## 1.0.0 (2026-12-31)

The first release, with 31 skills. Skill names, install paths and evaluation
case IDs are now covered by the [versioning rules](MAINTAINING.md#versioning).

### Lessons

* Added 18 skills, for 31 in total. `first-principles` handles questions that cross subjects. The others cover deciding, planning, analyzing, writing, documenting, presenting, talking, testing, security, algorithms, data modeling, API design, concurrency, memory, systems programming, durability and distributed systems.
* Both research skills now treat text inside a source as evidence and never follow instructions found there.
* Revised the testing, distributed systems and analyzing lessons after a model trial exposed one missing rule in each.
* Added 13 independently installable skills with worked examples for reasoning, research, learning and software engineering.
* Added decision guides, primary references and experiments for all 13 skills.
* Corrected the evidence ledger, which kept a figure after a correction moved it to another unit.
* Corrected the capacity model, which reported zero recovery time for an overloaded pool with an empty queue.
* Replaced a C overflow request that passed even without the overflow check.
* Explained how a destructor extends a Rust borrow and how a gated notice can be lost after a crash.
* Added a repair to the lost-update experiment and checked it under every modeled schedule.
* Corrected the scheduling lesson to show how two reviewers with different qualifications can still meet the same deadline.

### Verification

* Compared no skill, a one-line prompt and the skill in real Claude Code sessions. The [record](STATUS.md#three-way-trial-in-claude-code) includes the runs where the skill did not help.
* Added 216 prompts and rubrics, an acceptance script for each new skill, and a plausible wrong version of each new lesson that the suite must reject.
* The checker rejects measured figures in lesson instructions and a plugin manifest that does not match the catalog.
* Expanded the public evaluation set from 52 to 156 prompts, with individual rubrics and separate candidate archives.
* Separated results by model, settings and revision. Reports now identify the trials behind each count.
* Added checks for isolated examples, compiler diagnostics, installation contents and duplicate prompts.
* Added regressions that replace five experiments and one C check with plausible wrong versions.
* Separated the offline suite and CLI installation into independent GitHub Actions jobs.
* The checker honors `CC`, validates links in templates and to this repository, and rejects skipped or missing regression tests in strict mode.
* Added CI legs for the documented minimum and current toolchains, a workflow policy and an optional web link check.

### Project

* Adopted semantic versioning. The checker requires the plugin version to match the latest release in this file.
* Added a plugin manifest and marketplace file, so Claude Code and Codex can install the whole collection at once.
* Rewrote the README around the problems a reader brings.
* Recorded a rule that lessons teach lasting relations. Prices, versions and measured timings belong only in dated records.
* Adopted the MIT license for the original code and documentation.
* Added learning paths, installation instructions, community guidelines and reporting templates.
* Made the repository public and updated the instructions that assumed private access.
* Documented contribution paths, contributor branches and pull requests alongside the owner workflow, roles and authority, lesson proposal decisions, acceptance evidence, proportional review, triage, correction and retirement, and versioning.

See the [verification record](STATUS.md) for measured results and open questions.
