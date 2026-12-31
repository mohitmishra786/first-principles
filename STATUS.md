# Verification record

The first four waves and the Wave 5 quality work covered 13 skills. Wave 6 added
18 more and a plugin package. The [catalog](README.md) links all 31 skills and examples. The [checklist](PROGRESS.md) records the
incremental runs. The current release is 1.1.0. The project uses the MIT license.

## Package and behavior checks

`python3 tools/check.py --all --strict` passed 98 top-level checks locally.
These comprise an inventory, a prompt catalog, a workflow policy, a plugin manifest,
three checks per skill and one regression suite. The nested suite has 55 test methods. It prepares both modes of all 372 public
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
| first-principles | Making build and rollout free leaves 38 of 50 minutes. Splitting the tests over five machines cuts that part to 8, unless one long test dominates. |
| deciding | The better choice changes with days of use, and including the resale price moves the point where it changes. |
| planning | Lengthening a task off the longest path eventually moves the finish. The help pages example adds two days. |
| analyzing | One team is better within each ticket type and worse overall. Moving quick requests between channels changes both averages and leaves the total alone. |
| writing | The shortest version loses who acts, the deadline and the uncertainty. A longer one keeps them. |
| documenting | Changing a default turns a passing example stale, and the check reports it. |
| presenting | Two slides support nothing in the request, so removing them loses no reason. |
| talking | With different priorities a trade beats an even split for both people. With the same priorities no such trade exists. |
| testing | The first suite accepts two wrong programs. Each added limit value rejects exactly one of them. |
| security | A signed-in user opens another customer's invoice until ownership is checked. Joined input returns every record. |
| algorithms | A single pass matches the slow, obvious version for window maximums. A one-pass vote count names a leader even when no majority exists. |
| data-modeling | A loose rule accepts an order that shipped without payment. The strict rule rejects it. |
| api-design | Accepting more input is safe for old callers. Returning a new value may not be. |
| concurrency | Two withdrawals overdraw the account in some orders. The single-step version never does. |
| memory | The same reads miss the cache more often in one order, until the cache holds enough blocks. |
| systems-programming | One read returns part of a message, and an early close is reported as missing bytes. |
| durability | Without syncing the file, a crash after the rename can leave it empty. |
| distributed-systems | A lost reply charges twice without an identifier and once with it. Neither rule for a “started” record is right in both histories. |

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

### Three-way trial in Claude Code

On 2026-12-31 we ran real Claude Code 2.1.355 sessions with claude-haiku-5-5
and claude-sonnet-5-6. Each session was new, started in an empty folder and
loaded no personal settings or other servers.

**Does the agent open the right skill by itself?** With all 31 skills installed
as a plugin, Sonnet received one fitting prompt and one near miss for each. No
prompt named a skill. It opened the intended skill for 10 of the 31 fitting
prompts and no skill for the other 21. No near miss opened its own skill, and
two opened a different one. Installing the collection is therefore not enough.
Name the skill when you want it.

**Are the answers better when it is used?** We wrote problems that do not appear
in the lessons, each with a list of yes or no criteria, before running anything.
Each problem was asked plainly, with the added line “Reason from first
principles”, and with a request to use the skill. Another Sonnet session
graded each answer without being told the condition. It also marked an answer
that stated something materially wrong as a serious error.

| Run | Condition | Criteria met | Answers with a serious error | Median words |
| --- | --- | ---: | ---: | ---: |
| Haiku, 13 problems, 2 runs | No skill | 121/134 | 6/26 | 365 |
| | One line | 124/134 | 6/26 | 530 |
| | Skill | 130/134 | 4/26 | 445 |
| Sonnet, 13 problems, 2 runs | No skill | 126/134 | 1/26 | 335 |
| | One line | 127/134 | 0/26 | 422 |
| | Skill | 134/134 | 0/26 | 403 |
| Haiku after revision, 6 problems, 2 runs | No skill | 57/60 | 1/12 | 209 |
| | One line | 58/60 | 3/12 | 213 |
| | Skill | 55/60 | 1/12 | 254 |
| Sonnet after revision, 6 problems, 2 runs | No skill | 60/60 | 0/12 | 180 |
| | One line | 59/60 | 0/12 | 239 |
| | Skill | 60/60 | 0/12 | 186 |
| Haiku, final lessons, 16 problems, 4 runs | No skill | 300/328 | 11/64 | 385 |
| | One line | 300/328 | 15/64 | 498 |
| | Skill | 309/328 | 12/64 | 471 |

The pass mark was fixed before the first run. On each model the skill had to
meet more criteria than the one-line prompt, with no serious error in a problem
where the plain question had none. Otherwise the lesson got one revision and a
rerun.

* The first run met the first half on both models. It failed the second half because a testing answer on Haiku misstated which mistakes its tests catch. We revised the testing, distributed systems and analyzing lessons.
* The rerun used the three original problems and three new ones. It did not meet the pass mark. The skill scored below the one-line prompt on Haiku, and one testing answer again misstated what a test catches.
* We then fixed the size of a last, larger run and left the lessons unchanged after it. The skill met about three points more of the criteria than either alternative. Resampling the 16 problems gives a 95% interval of 0 to 6 points against no skill, and of slightly below 0 to 6 points against the one line. Serious errors were about as common in all three conditions.

This suggested a small gain in covering what a good answer needs, and no drop in
wrong statements. The [second grading](#second-grading-by-another-model) replaces it. Check the answer when a mistake would be costly.

The same author wrote the lessons, problems and criteria. A model did the
grading, and nobody checked its grades by hand. Answers could reveal their
condition through style. The 13 older skills were tested only for
activation, and so were algorithms, data modeling, documenting, memory and
systems programming.
These runs are not human-scored pairs, so they are kept apart from the counts
below. The answers are not published here.

**Does it work in another agent?** We installed all 31 skills from GitHub into
empty projects and asked OpenCode 2.7.0 with deepseek-v4.1-flash-free six public
prompts, each once with the skill named and once without. It opened the named
skill six times out of six. Without a name it opened the fitting skill for three
of the six. In the C task it also compiled and ran the bundled example. We read the six
named answers and found no material error. They were not scored or compared with answers
that had no skill installed.

### Second grading by another model

The first grades came from a Claude model using criteria written by the author
of the lessons. We therefore had GPT 6.3 Astra (Codex CLI 0.180.0, high effort) grade a
sample again. It saw the problem and three unlabeled answers in random order,
and no criteria. It was asked to judge as the person who has the problem and must
act on one answer, to check claims by hand, to quote anything it called wrong,
and to give no credit for length or style. This is still a model and not a person.

We tested the grader too. It caught all six errors that we planted. When ten sets
were shown again in reverse order, all 30 scores were within one point, and it
chose the same best answer seven times.

| Final 1.0.0 lessons | Condition | Usefulness of 5 | Answers with a serious error | Too long |
| --- | --- | ---: | ---: | ---: |
| Sonnet, 32 sets | No skill | 4.19 | 7 | 1 |
| | One line | 4.44 | 2 | 3 |
| | Skill | 4.59 | 1 | 2 |
| Haiku, 32 sets | No skill | 3.62 | 15 | 6 |
| | One line | 3.62 | 13 | 15 |
| | Skill | 3.53 | 13 | 20 |

* On Sonnet the skill beat no skill by 0.41 points (95% interval 0.03 to 0.81). Its lead over the one line, 0.16, could be chance (−0.12 to 0.47).
* On Haiku the skill did not help. Most objections concerned additions that nobody asked for, such as side notes and extra conditions.
* Astra found serious errors in answers that had met every criterion in the first grading. One of our analyzing criteria accepted the claim that moving requests between channels lowers the average of all requests, which is false. Trust this grading over the first one.

### One closing rule, tested on all 31 skills

Because the objections were mostly about additions, we wrote one closing rule and
added it to every skill. We tested it on the public transfer prompt of each skill, once on Haiku
and once on Sonnet, with the same grader and brief. The mark was fixed first. Against
1.0.0 the rule had to give at least equal usefulness, fewer answers judged too
long and no more answers with a serious error.

| 62 sets | Condition | Usefulness of 5 | Answers with a serious error | Too long | Median words |
| --- | --- | ---: | ---: | ---: | ---: |
| Haiku, 31 | No skill | 3.94 | 6 | 10 | 256 |
| | 1.0.0 | 3.39 | 9 | 26 | 373 |
| | With the rule | 3.90 | 5 | 16 | 292 |
| Sonnet, 31 | No skill | 4.52 | 1 | 3 | 177 |
| | 1.0.0 | 4.55 | 2 | 12 | 305 |
| | With the rule | 4.71 | 1 | 0 | 199 |

* The rule met the mark. Across both models it gained 0.34 points over 1.0.0 (95% interval 0.15 to 0.53).
* Version 1.0.0 scored below no skill on Haiku by 0.55 points (0.16 to 0.94). With the rule the difference is 0.03 and could be chance.
* With the rule the skills scored 0.08 points above no skill across both models. The interval runs from −0.13 to 0.31, so this test shows no general gain over a plain question.
* These prompts are short, and Sonnet already answers most of them well. The 32 sets above are harder and showed a gain on Sonnet. We have not repeated those with the rule.

The grader's usage limit stopped this run after 25 sets. The other 37 were graded
after it reset, with the same instructions and order.

### Why agents skip a fitting skill

We ran more Claude Code sessions in which no prompt named a skill. The normal
prompts had been used in the first trial. The transfer prompts had not been used in these trials.

| Setup | Prompts | Intended skill | Any skill |
| --- | --- | ---: | ---: |
| Sonnet, all 31 installed | normal | 9/31 | 9/31 |
| Sonnet, only the intended skill installed | normal | 20/31 | 20/31 |
| Sonnet, all 31 and a project line | normal | 30/31 | 31/31 |
| Sonnet, all 31 | transfer, twice | 4/62 | 5/62 |
| Sonnet, 13 descriptions reworded | transfer, twice | 5/62 | 5/62 |
| Sonnet, all 31 and a project line | transfer | 25/31 | 31/31 |
| Haiku, all 31 | transfer | 0/31 | 0/31 |
| Haiku, all 31 and a project line | transfer | 20/31 | 30/31 |

All 31 descriptions reached the model in full, so none was cut to save space.
The agent can usually pick the right skill but does not look for one when it
could answer directly. Rewording the descriptions made no useful difference
against a mark set beforehand, so we kept the originals. The [project line](README.md#install-everything)
tells the agent to look. With it, neither model opened a skill for 20 everyday
requests. On 31 near misses Sonnet never opened the excluded skill and opened a
different one nine times, up from two.

OpenCode with DeepSeek opened a skill for 2 of 10 transfer prompts without the
line in `AGENTS.md` and for 8 of 10 with it. It opened none for six everyday requests.

### Earlier attempts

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
zero fully isolated, human-scored pairs. Activation was not observed
in those sessions. No paid model API was used. The [manual procedure](evals/README.md)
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
