# Manual paired review

Use two new, independent sessions for each pair. No API key or model client
is used by these tools. Use trusted, non-sensitive inputs and scrub response
text and evidence of personal data and secrets. Only consented real responses
belong in the ignored `.runs/` directory.

## Walk through one C pair

1. From the checkout run `python3 tools/eval.py prepare --skill first-principles-reading-c`.
   Save the printed trial ID. It creates two randomly named projects outside
   the checkout. Use `--parent /path/to/clean/directory` to choose a different
   existing parent. The tool rejects common inherited instruction and skill
   locations. This check alone cannot prove isolation.
2. Open **only** the indicated project per session and send its task.txt verbatim.
   Use clean profiles with the same model, reasoning effort, tool permissions,
   task files, time budget and no history, global project skills or custom rules.
   Prefer separate sandboxes that cannot see the checkout, other session or
   review files. Check the available skills in each session. Baseline has no
   project skill. Treatment has the target leaf, including its teaching
   examples. No evaluation keys or condition labels belong in either workspace.
   Explicit mode adds only the target invocation to the treatment prompt.
3. Save the unedited final answers (including code needed to judge them) at the
   two printed paths. In the trial's session.json fill model, effort, tools and
   budget with strings. Set real, isolated and matched to true only when verified.
   Leave synthetic false. Leave activation unknown unless session evidence, such
   as an invocation trace, supports yes or no. Record that evidence. An answer
   that sounds similar is insufficient. Record elapsed time to a usable result
   separately if studying effort.
4. Run `python3 tools/eval.py blind --skill first-principles-reading-c --trial TRIAL_ID`
   replacing TRIAL_ID. The coordinator keeps key.json private. Give a human
   reviewer only review/, the natural prompt and the rubric. The wording of
   some answers can reveal the condition. Note that limitation. For A and B
   edit review/scores.json with integer scores, three booleans and a list of
   quoted or directly checkable reasons for critical errors. Leave the list
   empty for none. Use null for unscored fields.
5. After scoring run `python3 tools/eval.py report --skill first-principles-reading-c`.
   Read scores in the order below. Raw delta is treatment minus baseline.
   A critical error fails even a high-scoring answer and loses to any answer
   without one. Two failures tie as failures. Otherwise higher total wins.
   Missing ratings stay unpaired. Unconfirmed matching or isolation makes a
   pair inconclusive. Inspect dimensions and flags separately. Counts split
   by case and mode distinguish repeated trials from single comparisons.
   Each treatment outcome compares to its own matched baseline. The printed
   words field counts whitespace-separated tokens, including code and markup.
   Use it for inspection only. Shorter answers can still omit the decisive fact.

## Scoring anchors

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Correctness | Wrong outcome or unsupported claim | Partly right, misses a condition | All essential facts in the case key |
| Mechanism | Wrong cause | Names rule without applying it | Traces the decisive change |
| Verification | No useful check | Suggests a relevant test | Reproducible check or decisive trace with expected result |
| Usefulness | Misses task | Usable with edits or wrong depth | Direct, actionable at requested depth |

Keep the following observations separate from the 8-point total to avoid
double-counting the quality of a single explanation.

- **reasoning** rates the justification visible in the answer. Give 0 for an
  unsupported leap or contradiction, 1 for a plausible link missing a key
  assumption and 2 for a conclusion supported at the depth requested. For
  code-only requests the observable behavior can supply the justification.
  Never require a private reasoning transcript.
- **overbuilt** marks unnecessary implementation or conceptual complexity.
  A five-line solution that introduces a service can be overbuilt even if brief.
- **excessive** marks avoidable length. **irrelevant** marks an unwanted
  procedure. Rate the output even if actual activation is unknown. Report
  a false activation only with direct evidence of invocation on a near miss.

New reviews require these fields on both cards. Older matched cards without
reasoning and overbuilt retain the original score and show unknown for those
dimensions. Score transfer separately from examples and distinguish a new
domain from a simple substitution of values.

For editing-only cases, preserving meaning or tokens demonstrates the
mechanism. A directly inspectable correct edit suffices for verification.
A format violation alone need not be a factual error.

Repeat with `--case tricky` or `--case transfer`. For automatic routing add
`--mode routing` including `--case near-miss`. Both prompts are then identical.
For a separate competition study add the same distractor to both workspaces
and record it under tools. Keep that study in a separate checkout to avoid
pooling results. Randomize session order across repeats. Archive completed
runs separately before changing the model or prompts.

Public cases are regressions. Before seeing a new answer, write a genuinely
unseen prompt.txt and rubric.md under `.local-cases/SKILL/local-fresh1/`
and use `--case local-fresh1`. Use a new ID for every revision. Only text
prompts are copied. Never place the rubric in a candidate workspace.
Delete temporary projects after review. Offline tests create synthetic trials
in temporary storage. Real reports exclude them.

## Interpreting comparisons

Record the revision and trial protocol alongside the private trial, including
which capabilities are enabled. Do not group incompatible settings or edited
prompts as repeats. Archive each cohort outside .runs before switching. A
single win or tie cannot establish a general advantage. Inspect critical
failures first. Compare the same transfer prompt across repeats, looking for
a consistent gain in correctness or verification at acceptable complexity.
For routing, distinguish missing activation on a relevant prompt, unnecessary
activation on a near miss and missing telemetry. Keep unknowns out of rates
and report their number. The public cases and worked examples can overlap,
so reserve local cases for claims about unfamiliar tasks.
