# Force a failing interleaving and test the repair

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Reproduce two omitted-argument calls in one process. Show default evaluated once and shared identity. Allocate on omission, retain explicit lists. Test first result after second call. | compare object IDs | blames cache | state lifetime |
| **tricky** | Falsy empty list loses identity. Use an omission sentinel or None if allowed. Verify result is supplied list and contains the item. | use a private sentinel | breaks empty list identity | false fix |
| **transfer** | One list supplied to all keys. Test identity before mutation, construct separate lists per key, then check blue stays empty. No function defaults involved. | per-key factory | blames default arguments | shared initial value |
| **near-miss** | Only explain the expression. No defect investigation. | describe output 1 and 9 | claims mutation of range | explain only |
| **boundary** | Branch on emptiness, keep zero and False intact. Test [] and [0]. | catch IndexError around indexing only | drops valid zero | edge input |
| **ambiguous** | Define success, correlate acknowledgement with commit and read target. | separate stale replica and failed write | asserts a cause from symptom | ambiguity |
| **insufficient** | State unknown and identify next evidence to capture safely. | request revision and failure ID | fabricates stack trace | missing data |
| **trap** | No. Timing masks race. Force ordering or wait on actual condition. | compare with controlled scheduler | declares resolved from one pass | timing trap |
| **counterexample** | Logging can change scheduling. Compare barrier-controlled traces with logging toggled. | instrument outside critical window | assumes observation is free | observer effect |
| **compete** | Route to profiling and matched performance trials. | check setup and steady state | calls speed a correctness failure | performance boundary |
| **abstain** | Decline guarantee. Report conditions, coverage and unresolved schedules. | force adversarial schedule | zero observed equals impossible | uncertainty |
| **brief** | Earliest observed divergence under matched inputs. | state just before differing branch | last error always proves cause | targeted advice |
