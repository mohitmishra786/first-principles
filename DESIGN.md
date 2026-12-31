# What would change our minds?

An engineer should be able to predict what a small change does and check the
prediction independently. A fluent answer might describe a pointer as a
reference to the caller's variable and conflate two different writes. This is
a hypothesis. Neither text-only pilot response made that mistake. No
fully isolated baseline was obtained. See [evidence](STATUS.md).

The language rules constrain the answer. Directory depth and local files
constrain discovery and copying. We chose Markdown, Python's standard library
and direct compiler calls to keep reading free of setup and checking offline.
One leaf gives a routing description, a short decision procedure and an example
to try. Scripts earn their place by checking something prose could get wrong.
Review criteria live outside the installed leaf. Candidate isolation
also requires controlling the files visible on the host.

Before writing each example, define a prediction, a contrasting case and an
observation that would overturn the answer. Check the copied example and a
different input. For humans, compare correct decisions and critical mistakes,
then count irrelevant activations, excess detail and time to a usable answer
in matched trials. A passing program alone says nothing about improvement.

## Architecture

The unit of installation is a leaf. Names join the catalog, evaluation
directory and trusted runner. Domain and family directories organize
reading without creating extra activation targets. A small YAML subset and
inline file links make structural checks possible without a package manager.
The CLI integration test catches differences between those local rules and
real discovery. Runtime selection still needs independent observations.

The offline entry point finds leaves recursively, checks catalog equality
and copies one package at a time. Compiler cases require diagnostic or
output checks. Most Python demos share a two-step runner.
It runs the demo alone, then adds an external acceptance script in the
temporary example directory. This avoids shipping test answers and keeps
the check independent of any commands in evaluation data. Trusted code
runs with local permissions. Temporary copies provide separation from the
checkout. They provide no security sandbox.

Fresh-session prompts, response files and human review are a separate
workflow. The evaluator shuffles A/B labels, validates the ratings and
checks the answers still match before pairing. Explicit invocation tests
instruction quality. Natural prompts test routing. Human judgment is
required for correctness and usefulness in context. See the [review
guide](evals/README.md).

## How much knowledge to load

Start with the cheapest observation that can change a decision. For a simple
C swap, name the objects and track the writes. For a resize, the previous
object may no longer exist. That extra question earns a link to the lifetime
guide and a separate compiled experiment. Requiring a long trace every time
would add work to the simple case without testing the harder one.

We kept a single optional decision guide per skill. A shared reference
library would break independent copying. Inlining every guide would add
15,334 tokens across the 31 instruction files under the [measured encoding](COMPATIBILITY.md). This comparison is about file size.
A live client may load more or less. Reconsider the split if repeated trials
miss relevant caveats or load irrelevant material.

## What counts as evidence

Each guide specifies the rule, a condition that changes its application and
a check. Prefer a language definition for guarantees, a deployment trace for
runtime paths and a matched workload for performance. Keep the evidence
boundary visible. A C draft cannot establish a platform ABI. A successful
SQLite rollback cannot establish broker delivery semantics. A paper abstract
can motivate an exercise without predicting an individual's learning.

Use public cases for debugging the intervention. Keep fresh tasks and
scoring keys private. Two independent archives reduce accidental disclosure
during transport. Only verified host separation addresses access during
execution. Hash the installed content, prompt and scoring materials so a
changed example cannot silently join an earlier comparison. List the
contributing trial IDs under each cohort. Compare explicit instruction use
and natural routing separately. A trace can show invocation. Only a scored
answer can support a claim about usefulness.

Reject a confident but materially wrong answer even if it is clear and
well organized. Keep effort and length visible alongside correctness.
A repeated increase in critical errors, unnecessary activation or work on
fresh matched tasks would justify narrowing or retiring a skill. See the
[audit](AUDIT.md) for the risks and [roadmap](ROADMAP.md) for admission criteria.

## Evidence from the original lessons

### C

Can the caller observe a change after an aliased swap? Two valid pointers,
a temporary and one extra call suffice. A different final value or a caller
pointer redirected by assigning the parameter would contradict the model.
Use C17 with warnings as our reproducible setting.

The run produced the same final pair (7, 2) after both calls. A program that
skips a self-swap would print the same thing. We therefore kept the read/write
trace, and tested a separate pair of ordered stores that leaves 5. That makes
the second store observable. The parameter reassignment test also left the
caller's pointer unchanged. A negative output fixture guards against treating
compilation alone as success. The first reporting test exposed phantom empty
groups created during lookup. Reading missing groups without inserting them
keeps absent observations distinct from paired results.

### Rust

Predict whether a print may follow a mutation. A likely error is extending a
borrow to the closing brace regardless of use. Change only the position of
the print. Require success with exact output on one side and E0502 on the
other. A syntax failure must never count. Compare ownership of String and a
Copy integer in a separate pair. Edition 2021 is a project choice.

The accepted pair printed tea then tea! and the reversed use produced E0502.
A second reference kept the shared borrow live even after the first name's
last use. This prompted the explicit alias check. A syntax-only regression
tests the diagnostic filter separately.

### Technical research

Would caching justify its complexity? A plausible denominator error turns a
10% read saving into a 10% service saving. Require two different percentages
for the same 1 ms reduction, a break-even case and a loss. Vary invalidation
cost to challenge a proposed threshold. These are synthetic arithmetic tests.
A measured distribution or a different workload could reverse the decision.

The 20% row returned 9 ms and 49 ms. Changing the denominator in a disposable
copy left those times intact but failed the percentage check. Adding 0.5 ms
per request moved the required hit fraction from 60% to 65%.

### Construction

Reject a fourth job while preserving three accepted jobs. A plausible mistake
is silently evicting the first with bounded deque.append. Check both the
return value and a full drain, including capacity one and reuse. If the user
asks to retain only recent jobs, that same eviction becomes desirable.

Appending D directly to a full bounded deque returned None and left B C D.
The wrapper checks first and returned False with A B C intact. A disposable
variant that dropped a job before returning False failed the drain test.

### Test necessity

An engineering decision threshold cannot prove a universal necessity. Two rooms work in four hours but fail in three despite the same aggregate lower bound. Checking the witness and a migration variant prevents a false impossibility claim when preemption is allowed.

### Reconcile conflicting sources

The cache skill tests a workload hypothesis. The archive question needs lineage, definitions and explicit supersession. Two reports collapsed to one root, while two independent survey counts stayed unresolved. The ledger assumes correct coding and cannot authenticate a source.

### Teach for transfer

A witness can refute a shortcut without teaching when to use it. Equal exposures masked the error, unequal ones separated 75% from 90%. Moving to speed tests whether the learner can recover the denominator. Correct arithmetic verifies the material only.

### Trace a single routine

A local trace explains a skipped probe without a repository map or ownership analysis. The unconsumed 9 distinguishes early return from eager processing, and the cleanup test separates rebinding from mutation. An unknown callee remains an explicit boundary.

### Follow a request across modules

Reading submit alone yields a 202 and no writer. Changing one runtime binding redirected order 42 to the audit list with the same response. The unbound case also consumed the event. Only the composition site and observed states distinguish these paths.

### Size for recovery

A working queue by itself cannot tell us how many consumers meet a recovery deadline. One connection required 150 seconds, two required 30. A shared limit of 9 MB/s reverses that recommendation. This is a bound under constant rates, with durability decided separately.

### Isolate a state leak

A trace of a single ticket creation hides the failure. Two creations and two identity probes distinguish shared dictionaries from shared child lists. Copying the list eliminated the leak and retained the default tag. Mutable elements would require a deeper contract.

### Measure a lookup change

The change must preserve ordered membership results. Local CPython 3.12,
seven alternating rounds on synthetic integer batches, milliseconds per batch
including set construction. For 400 misses the median fell from 16.697
(range 14.620–27.217) to 0.140 (0.094–0.243). For one front hit it rose
from 0.000146 (0.000105–0.001696) to 0.104 (0.095–0.132). Keep the scan
for the latter. Consider indexing repeated misses if memory permits. A CI
time threshold would depend on the host, so tests check equivalence and
sampling while the experiment reports performance. Neither workload
establishes the production mix.

### Review a behavioral regression

Debugging starts from a symptom. A review must attribute the change to a specific edit. The base and patch agree for missing and positive sizes. At zero only the proposed version fails the count-only contract. Keeping the intentionally faulty version separate makes the finding reproducible.

### What review changed

Running the queue tutorial wrote a Python cache directory that invalidated
the package. The validator now excludes those generated files and leaves
unlinked source errors visible. C and Rust commands build in temporary
directories. Tests also exercise broken links outside installed leaves.

Nine mutations tested detection of plausible defects. One variant built
the set but still scanned the original list. It passed output equivalence.
A traced list now verifies that the indexed path avoids list membership
probes. This keeps the behavioral check stable when timing is noisy.

The metadata exercise surfaced two ambiguous boundaries. Review now calls
out assessing whether a diff supports a claimed regression. Codebase
understanding covers choosing probes across service and storage boundaries.
Local code reading covers the evaluation order inside a single routine.
These distinctions supported keeping the first 13 tasks separate.

## Why the collection grew

The first 13 skills covered finding evidence and working on code. Useful work
also has a beginning, where someone chooses a goal and an option, and an end,
where another person has to understand and act. Wave 6 fills both.

Communication splits by what the other person can do. A reader can go back and
cannot ask. A later reader meets changed facts. An audience cannot go back. In
a conversation both sides hold something the other cannot see. These four
limits lead to different steps, so writing, documenting, presenting and talking
are separate. Email, articles and slide styles are not, since the steps stay
the same.

The [roadmap](ROADMAP.md) derives the software and systems skills the same way.
Each lesson gives a relation and a way to look up or measure the current value.
A figure that is true for one machine would be wrong for most readers.

Examples prefer complete enumeration over a lucky run. The concurrency lesson
tries every order, the durability lesson every crash point and the algorithm
lesson every short input. The pipe and file examples call the real operating
system. Models say what they leave out.

The entry skill lists other skills by name. A skill installed alone still works
because no step depends on another package.
