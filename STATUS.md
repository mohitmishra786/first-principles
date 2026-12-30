# Verification record

The initial four waves and Wave 5 quality work are on `main`. The [catalog](README.md)
links 13 skills and examples. The [checklist](PROGRESS.md) records the
incremental runs. The repository is public and has no versioned release. The project uses the MIT license.

## Package and behavior checks

`python3 tools/check.py --all --strict` passed 43 top-level checks locally.
These comprise an inventory, a prompt catalog, a workflow policy, three checks per
skill and one regression suite. The nested suite has 51 test methods. It prepares both modes of all 156 public
prompts in temporary directories, compares the candidate contents and checks
the scoring workflow using synthetic records. It also tests broken examples,
invalid packages and deliberately altered behavior. These are software tests.

| Skill suffix | Distinguishing observation |
| --- | --- |
| reading-c | Same-address swap leaves 7 unchanged. Reassigning the parameter leaves the caller pointer intact. A resize without its overflow check now fails. |
| reading-rust | Last use before mutation prints tea then tea!. Later use fails with E0502. Moving a String produces E0382 on reuse. Adding a Drop implementation to a borrow holder produces E0502. |
| technical-research | At 20% hits the predicted service saving is 2%. Extra costs move the required hit rate from 60% to 65%. |
| building | Rejection preserves A B C. Rolling history keeps B C D. |
| thinking | Two rooms fit the sessions in four hours and fail in three. |
| research | A correction supersedes the copied source. Competing independent counts remain distinct. |
| learning | Changing exposure breaks an unweighted average. Equal-distance travel averages 40 km/h in the transfer case. |
| code-reading | A missing reading skips the probe. Zero is logged. An early return leaves 9 unread. |
| codebase-understanding | Same 202 response, different consumers. The preview handler writes only to the audit list. |
| system-design | Under the stated model one connection drains in 150 s and two in 30 s. |
| debugging | Distinct dictionaries shared a tag list. The corrected version retained the defaults independently. A checked write keeps both updates in all six modeled schedules. |
| optimization | Setup cost reversed the result for early hits. See [measured ranges](DESIGN.md). |
| code-review | The proposed default turns zero into 25. The test reproduces the regression against the base. |

Local toolchains were Python 3.12, GCC 14.2 and rustc 1.101. The knowledge
review used Python 3.13 with the same compilers in a container without network access. Missing
compiler simulations produced two skips in default mode and two failures
in strict mode. GitHub Actions passed the [Wave 1 base](https://github.com/mohitmishra786/first-principles/actions/runs/51988840989),
[13-skill checkpoint](https://github.com/mohitmishra786/first-principles/actions/runs/51991257297)
and [refined implementation](https://github.com/mohitmishra786/first-principles/actions/runs/51991896601).
A fresh GitHub clone at fa5c68e passed the strict suite, a separate
34-test run and the installation matrix. [Both hosted jobs](https://github.com/mohitmishra786/first-principles/actions/runs/52021174359)
passed for the same revision. See [branch runs](https://github.com/mohitmishra786/first-principles/actions?query=branch%3Amain)
for the current revision.

## Installation and context

The [compatibility matrix](COMPATIBILITY.md) distinguishes source checks,
individual and bulk CLI installation, and runtime uncertainty. Local and
authenticated GitHub sources both produced 13 isolated copies and 26
filesets in the four-client bulk test. On main, [both CI jobs](https://github.com/mohitmishra786/first-principles/actions/runs/51995224044)
passed after separating npm integration from the deterministic suite.

## Behavioral evidence and limits

**Wave 5.** Ordinary and isolated Codex CLI runs returned HTTP 401 before
inference, including a retry after reconnecting to the workspace. Separate Linux mounts for baseline and treatment verified the
absence of the sibling workspace and checkout in both modes of a C transfer
task. There were no eligible pairs. Sessions that produced no answers
are missing observations. The earlier pilot remains
inconclusive. Thirteen new unpublished local cases were reserved outside
version control and were not used to revise answers. The automated suite
prepares 312 public pairs, checks archives and exercises synthetic scoring.
A separate local check prepared 26 private pairs across both modes and
verified that the archives excluded reviewer files. Neither exercise generated
a model answer.

**Historical C transfer pilot.** Two fresh agent contexts received the same transfer
question with a one-minute budget and no tools. The second received the C
instructions inline. Both correctly identified the unchanged caller pointer,
the change to y and a double-pointer fix. The second added a state table
and distinguished redirecting from writing. Whitespace counts including
code and table syntax were 74 and 183. That difference motivated a more
selective instruction about tables. It does not establish a quality gain.

The text-only pilot shared a filesystem and had no independent human
scores. It remains inconclusive and excluded from win counts. There are
zero fully isolated, human-scored pairs. Explicit and automatic activation
remain unknown. No paid model API was used. The [manual procedure](evals/README.md)
works with two independently authenticated sessions.

### Description selection with GPT-6 Luna

At 55edb3d a fresh GPT-6 Luna context chose one skill or none for each
of 65 shuffled public prompts. It received the names and descriptions,
without the case labels or key in its input. The first attempt returned no
selections. One retry produced a complete list. We compared those choices
with targets fixed before the run.

| Public case | Criterion | Matches |
| --- | --- | ---: |
| normal | Select the source skill | 13/13 |
| tricky | Select the source skill | 12/13 |
| transfer | Select the source skill | 13/13 |
| compete | Select the route indicated by the case rubric | 13/13 |
| near-miss | Avoid the source skill, allowing another relevant choice | 13/13 |

The single mismatch was abstention on the empty-class percentage question.
It asks whether two percentages should be averaged. A concise correction
could be appropriate without a lesson. We kept the original target in the
51/52 result and checked that interpretation separately.

A second fresh Luna context classified 12 new shuffled questions about rates.
It selected learning for all four explicit teaching requests and abstained
on all four answer-only requests. It also abstained on four open questions
without a stated teaching goal. These last four were exploratory. This
pattern supports keeping the learning trigger narrow. When measuring routing,
mark ambiguous teaching intent before a run and judge the mathematical
answer separately. No score was changed after seeing a selection.

To reconstruct the public input at 55edb3d, sort SKILL.md paths lexically,
number from 1 and reserve 0 for no skill. In that order collect normal,
tricky, transfer, compete and near-miss from each cases.json, then shuffle
the single list using Python 3.12 random.Random(52197).shuffle. Show only
numbered prompts and the numbered menu of names and descriptions.
These were model-assisted classification exercises on a shared filesystem.
They did not measure client activation, answer quality or a causal improvement.
The private reserve was excluded.

### Earlier description exercise

On 52 public cases, two fresh evaluators each received only names,
descriptions and the same shuffled natural prompts. They selected one
skill or none. The first matched 37 of 39 intended choices. A patch claim
went to technical research and cross-component measurement went to local
code reading. After clarifying the descriptions, a second evaluator
matched 39 of 39. Both avoided the excluded target on all 13 near misses.
That check allows a different relevant skill. It does not require abstention.

Using the corresponding historical checkout, sort paths to SKILL.md lexically, number
them starting at 1, take each cases.json in file order and shuffle the
combined list with Python 3.12 `random.Random(761).shuffle`. Hide the case
IDs, directories and expected choices. Use 0 for abstention. The first pass
used the descriptions at 96ffc52 and the repeat used those at 3458575.
These are small, reused public cases in a classification exercise. They
cannot establish automatic routing, an unseen-case gain or statistical
significance.
