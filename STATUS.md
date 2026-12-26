# Verification record

All four waves are implemented on `feature/waves-2-4`. The [catalog](README.md)
links 13 skills and examples. The [checklist](PROGRESS.md) records the
incremental runs. No merge, public release or license selection is implied.

## Package and behavior checks

`python3 tools/check.py --all --strict` passed 41 top-level checks locally.
These comprise one inventory check, three checks per skill and one regression
suite. The nested suite has 21 tests. It prepares both modes of all 52 public
prompts in temporary directories, compares the candidate contents and checks
the scoring workflow using synthetic records. It also tests broken examples,
invalid packages and deliberately altered behavior. These are software tests.

| Skill suffix | Distinguishing observation |
| --- | --- |
| reading-c | Same-address swap leaves 7 unchanged. Reassigning the parameter leaves the caller pointer intact. |
| reading-rust | Last use before mutation prints tea then tea!. Later use fails with E0502. Moving a String produces E0382 on reuse. |
| technical-research | At 20% hits the predicted service saving is 2%. Extra costs move the required hit rate from 60% to 65%. |
| building | Rejection preserves A B C. Rolling history keeps B C D. |
| thinking | Two rooms fit the sessions in four hours and fail in three. |
| research | A correction supersedes the copied source. Competing independent counts remain distinct. |
| learning | Changing exposure breaks an unweighted average. Equal-distance travel averages 40 km/h in the transfer case. |
| code-reading | A missing reading skips the probe. Zero is logged. An early return leaves 9 unread. |
| codebase-understanding | Same 202 response, different consumers. The preview handler writes only to the audit list. |
| system-design | Under the stated model one connection drains in 150 s and two in 30 s. |
| debugging | Distinct dictionaries shared a tag list. The corrected version retained the defaults independently. |
| optimization | Setup cost reversed the result for early hits. See [measured ranges](DESIGN.md). |
| code-review | The proposed default turns zero into 25. The test reproduces the regression against the base. |

Local toolchains were Python 3.12, GCC 14.2 and rustc 1.101. Missing
compiler simulations produced two skips in default mode and two failures
in strict mode. GitHub Actions passed the [Wave 1 base](https://github.com/mohitmishra786/first-principles/actions/runs/51988840989),
[13-skill checkpoint](https://github.com/mohitmishra786/first-principles/actions/runs/51991257297)
and [refined implementation](https://github.com/mohitmishra786/first-principles/actions/runs/51991896601).
See [branch runs](https://github.com/mohitmishra786/first-principles/actions?query=branch%3Afeature%2Fwaves-2-4)
for the current revision.

## Installation

`python3 tools/discovery.py` with skills CLI 1.12.2 and Node 24 matched
all catalog names and checked each selected copy in a separate temporary
Git project. The verifier checks for one installed leaf, reads its metadata
and compares source files. This covers project-local copying for Codex.
Other clients, global installs and live client selection remain unverified.

## Behavioral evidence and limits

**C transfer pilot.** Two fresh agent contexts received the same transfer
question with a one-minute budget and no tools. The second received the C
instructions inline. Both correctly identified the unchanged caller pointer,
the change to y and a double-pointer fix. The second added a state table
and distinguished redirecting from writing. Whitespace counts including
code and table syntax were 74 and 183. That difference motivated a more
selective instruction about tables. It does not establish a quality gain.

The isolated Codex CLI attempts returned HTTP 401 before producing answers.
The text-only alternative shared a filesystem and had no independent human
scores. It remains inconclusive and excluded from win counts. There are
zero fully isolated, human-scored pairs. Explicit and automatic activation
remain unknown. No paid model API was used. The [manual procedure](evals/README.md)
works with two independently authenticated sessions.

**Description exercise.** Two fresh evaluators each received only names,
descriptions and the same shuffled natural prompts. They selected one
skill or none. The first matched 37 of 39 intended choices. A patch claim
went to technical research and cross-component measurement went to local
code reading. After clarifying the descriptions, a second evaluator
matched 39 of 39. Both avoided the excluded target on all 13 near misses.
That check allows a different relevant skill. It does not require abstention.

To reproduce the input order, sort paths to SKILL.md lexically, number
them starting at 1, take each cases.json in file order and shuffle the
combined list with Python 3.12 `random.Random(761).shuffle`. Hide the case
IDs, directories and expected choices. Use 0 for abstention. The first pass
used the descriptions at 96ffc52 and the repeat used those at 3458575.
These are small, reused public cases in a classification exercise. They
cannot establish automatic routing, an unseen-case gain or statistical
significance.
