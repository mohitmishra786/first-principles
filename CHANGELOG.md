# Changelog

## Unreleased

### Lessons

* Added 13 independently installable skills with worked examples for reasoning, research, learning and software engineering.
* Added decision guides, primary references and experiments for all 13 skills.
* Corrected the scheduling lesson to show how two reviewers with different qualifications can still meet the same deadline.

### Verification

* Expanded the public evaluation set from 52 to 156 prompts, with individual rubrics and separate candidate archives.
* Separated results by model, settings and revision. Reports now identify the trials behind each count.
* Added checks for isolated examples, compiler diagnostics, installation contents and duplicate prompts.
* Separated the offline suite and CLI installation into independent GitHub Actions jobs.
* The checker honors `CC`, validates links in templates and to this repository, and rejects skipped or missing regression tests in strict mode.
* Added CI legs for the documented minimum and current toolchains, a workflow policy and an optional web link check.

### Project

* Adopted the MIT license for the original code and documentation.
* Added learning paths, installation instructions, community guidelines and reporting templates.

See the [verification record](STATUS.md) for measured results and open questions.
