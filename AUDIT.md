# What would justify a skill?

A capable model can often state a familiar rule. In the earlier C pilot
both answers got the values right. More instructions can add a gratuitous
table or anchor the answer to an irrelevant example. A useful intervention
changes a decision, catches a specific mistake or reduces the work of
checking it. Plausible failure modes below are hypotheses about answers,
not claims about population error rates.

Test the rule with a case that breaks the shortcut. Change the domain
while keeping the mechanism, then reverse one premise. Favor a short
decision cue and optional evidence over compulsory output. Check actual
consequences separately from clarity. Retain a separate leaf when its
trigger, decisive observation and failure cost differ. Merge or retire it
if blinded repeated trials on unfamiliar tasks show no useful distinction,
higher error rates or added effort without benefit.

## Inspection at 813da5d

All 13 leaves copied and their examples passed. Each had four public
cases, a short instruction and no optional decision reference. The
examples were readable, but none alone established broad transfer.
For each row the test is also the criterion for revising the package.
The final column marks where a confident answer should stop or reroute.

| Leaf suffix | Risk or missing mechanism | Distinguishing check | Limit |
| --- | --- | --- | --- |
| thinking | Packing treated as a general proof | Reverse an implication and vary a causal confounder | Skip edits |
| research | Root ID assumed known | Trace selective reports to missing units | Withhold an unsupported rate |
| learning | Worked result mistaken for learning | Vary exposure then ask for delayed recall | Respect answer-only requests |
| reading-c | Swap hides bounds and allocation | Check array decay, ownership and a failed resize | No ABI guess |
| reading-rust | Last use shortcut hides destruction | Compare dynamic borrow errors and scope exit | Require concrete trait bounds |
| technical-research | Means hide validity and semantics | Reconcile a spec with a measured implementation | No p95 inference |
| building | Sequential guard copied to concurrent callers | Account for in-flight work and atomic admission | Avoid production guarantees |
| code-reading | Single loop hides unwinding | Trace recursive exits and callbacks | No invented schedule |
| codebase-understanding | Dispatch hides commit boundary | Correlate publish, replay and persistence | No inference from a diagram alone |
| system-design | Fluid average hides skew | Budget a hot partition and failure domain | No latency percentile guarantee |
| debugging | One stable leak hides intermittency | Force an interleaving and challenge the fix | Distinguish reduced frequency from elimination |
| optimization | Throughput proxies hide tails | Compute setup crossover and bound the gain | Require equivalent semantics |
| code-review | Single comparator hides compatibility | Exercise cleanup failure and concurrent access | No speculative blocker |

## Tooling findings

The original report keyed summaries only by mode and case. Adjacent
candidate folders could be read together on a shared host. A four-ID
allowlist prevented expansion. Several questions assumed prior context.
The installer checked for missing files but accepted extras. The sole CI
job exercised no installation path. The README pointed at a historical
branch. These observations motivate targeted regressions before edits.
Keep the three-level layout while both structural checks and actual CLI
discovery agree. Revisit it if a supported client loses descendants.

## Wave 5 review

This is a second inspection of the artifacts and executable evidence.
It does not substitute for independent user testing. The [catalog](README.md)
links each worked example and decision guide. Compare the [measurements](COMPATIBILITY.md)
with the [test record](STATUS.md) before inferring runtime behavior.

| Perspective | Question and finding | Change or remaining limit |
| --- | --- | --- |
| Beginner | Can I check a claim before installing anything? The earlier entry point emphasized a synthetic cache calculation. | Lead with a measured workload reversal, a runnable command and direct paths to all 13 guides. Comprehension still needs observation. |
| Experienced engineer | Can the rule fail on a real boundary? A guide incorrectly made universal reviewer eligibility necessary. | Two disjoint pairs of tasks refute it. The executable check also overloads one reviewer and restores feasibility by changing one permission. |
| Agent with limited context | Can I route a simple request without opening every example? Does the copy contain extra files? | Inspect exclusions, count descriptions separately and compare installed files byte for byte. Client loading and automatic activation remain unobserved. |
| Researcher | Can I audit sources and trace a reported win? Authentication failed, publisher pages were inaccessible and the report omitted cohort membership. | Mark abstract and metadata limits, require isolation evidence and list trial IDs under each cohort. Synthetic scores never enter real counts. |
| Contributor | Can I add a case without depending on an earlier question or shipping the answer? | Keep stable case IDs, enforce prompt uniqueness and check candidate contents. Human review is still needed for meaning and contextual independence. |
| Maintainer | Can I tell a broken compiler example from a registry outage? Does the default install follow the maintained branch? | Separate offline and npm jobs, point instructions to main and verify authenticated copies independently. Hosted toolchain versions may change. |

All 36 distinct external documentation and source URLs outside this
repository returned HTTP 200 during the link check. Availability can change.
A reachable URL alone does not establish the proposition cited. In particular,
the Amdahl citation establishes the publication identity. The speedup check
uses the stated fixed-work model and exact fractions.

## Knowledge review from 0914ffa

This review challenged each lesson with an alternative that gives the same
answer on the first example, then looked for an input that separates them.
At the base revision the strict suite passed all 42 checks, so none of the
issues below was visible to it. High means the shipped material returned or
taught a wrong result. Medium means its check could not tell a correct version
from a wrong one, or the text left out a deciding condition. Low is a wording,
rubric or scope correction.

| Skill suffix | Severity | Observed issue at the base | Result |
| --- | --- | --- | --- |
| research | High | A correction moving 120 entries to 120 members left the entries total standing. The ledger filtered by unit before applying corrections. | Corrections apply first. The entries total is now empty. |
| system-design | High | `recovery(0, 40, 20)` returned 0 seconds for a pool that falls behind forever. | Returns None. An exactly balanced empty queue still returns 0. |
| reading-rust | High | “Last required use” predicts that a finished struct holding a borrow permits mutation. With a Drop implementation rustc rejects it with E0502. | The rule names the implicit drop. One example compiles and its Drop variant must fail. |
| reading-c | Medium | The SIZE_MAX request was refused even with the overflow check deleted, because the wrapped size was still huge. | The new count wraps to one int. Deleting the check fails the example. |
| debugging | Medium | The “repair” was the old code run on two serialized schedules. | A checked write keeps both updates under all six orders. |
| codebase-understanding | Medium | The guide warned about a repeated notice but not a lost one. Gating the send on a new row loses it after a crash. | The probe shows the loss and an outbox that keeps the notice. |
| thinking | Medium | A greedy assignment passed every check although it wrongly rejects a feasible order. | That order is now checked. |
| code-reading | Medium | Success was checked at depth zero, where nested and flat cleanup look identical. | Checked at depth one. |
| optimization | Low | The guide did not say that a set raises TypeError for an unhashable query that a scan answers. | Stated and checked. |
| learning | Low | The rubric omitted a question that gives each group one vote, although the guide allows it. | Accepted as an alternative. The lesson is unchanged. |
| technical-research | Low | The guide stated the no-store prohibition without the must-understand exception in RFC 9111 §5.2.2.3. The nearest-rank index matched integer arithmetic for 1 to 20,000 samples. A validation cost on hits moves the 60% threshold to 75% at 2 ms and makes the target unreachable above 4 ms. | Exception stated. The model is unchanged. |
| building | None | Four producers, three consumers and failing jobs completed 6,000 accepted jobs once each and recovered all three slots. | Unchanged. |
| code-review | None | When write and close both fail, the base reports the close error and the patch reports the write error. The guide already asks which one the caller should see. | Unchanged. |

The debugging and codebase-understanding regressions failed at the base because
the behavior was absent, not because existing output was wrong. The optimization
check records behavior that already held. Two smaller corrections were made
alongside. The research rubric accepts a reasoned minimum of 80 loans, and one
persistence prompt was reworded because its question was hard to parse.

**Sources.** We read the passages behind the cited claims in RFC 9110, RFC 9111,
N1570, PostgreSQL 16, Python 3.12, the Rust Book, the Rustonomicon and the AWS
outbox page. For the Cochrane Handbook, the SRE chapters, the Lean chapter and
the Google guides we confirmed only that the cited sections exist and cover the
topic. N1570 references were missing for linkage, plain char and offsetof
and have been added. The two learning citations were checked against abstracts
only. Amdahl's paper was not read.

**Missing subject coverage.** These are gaps, not errors. No leaf ships a C
example with two translation units, a check of two competing callers in a
review, a cache model that charges validation only to hits, or a system model
with bursty arrivals. The building experiment uses one thread. The learning
experiment checks fixed arithmetic and cannot observe a learner.

**Still needs people or a runtime.** These checks show that examples behave as
described. They do not show that a reader or an agent answers better. Teaching
transfer, review judgment and activation need the paired trials described in
[the review guide](evals/README.md).

## Wave 6 risks

Each row names the mistake a new lesson is meant to catch and the check that
separates it. The regression suite in `tools/test_check.py` replaces one part of every lesson with a
plausible wrong version and requires the lesson's own checks to fail.

| Leaf suffix | Mistake | Distinguishing check | Limit |
| --- | --- | --- | --- |
| first-principles | A stated limit dropped as a habit, or analysis without an answer | Keep the total and make one step indivisible | Skip settled routine tasks |
| deciding | Average hides a loss the owner cannot survive | Add a cost to one option, then to both | No value judgments for the person |
| planning | Finish date looks equal while risk is found late | Move the test after the work it could end | No date without comparable work |
| analyzing | Total credited to the approach | Give both groups the same mix | No cause from association |
| writing | Doubt or responsibility lost in a cut | Compare with facts listed first | Word matching cannot judge meaning |
| documenting | Works on the author's machine | Start clean, then repeat a step | Untested steps are marked |
| presenting | Evidence cut because it looks minor | Trace what the request rests on | No invented figures |
| talking | Motive stated as fact, or the middle taken as fair | Ask about priorities, then trade | Safety comes before technique |
| testing | Expected value copied from the code | Insert a plausible mistake | Passing proves only what is checked |
| algorithms | Hidden assumption beats the floor | Enumerate small inputs with ties | Growth is not speed |
| data-modeling | Check passes on a missing value | Store a shipped order without dates | Business rules change |
| api-design | New result treated as harmless | Compare accepts and returns separately | Names cannot show changed meaning |
| security | Signed in taken as allowed | Request another user's record | Never declare a system secure |
| concurrency | Atomic parts assumed to make an atomic whole | Try every order, including two rows | Model omits weak memory ordering |
| memory | One layout called faster | Change which fields are read | Sizes come from the target |
| systems-programming | One read taken as one message | Hold a second copy of the write end | Limits come from the system |
| durability | Atomic taken as ordered | Drop either sync | Model, not a file system guarantee |
| distributed-systems | Silence taken as failure | Lose the reply and not the request | Overlap alone does not order writes |

The author of the lessons also wrote these checks and cases. An independent
reviewer may find mistakes that neither covers.
