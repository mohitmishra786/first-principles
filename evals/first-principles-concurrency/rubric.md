# Find an order that breaks the rule

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Both can pass the check. Give the numbered order. Join the check and change in one conditional update and check the changed rows. | a lock around both steps | locks only the subtraction | check then act |
| **tricky** | Yes. Both read the old state and write different rows. Use serializable with retry, or lock what the rule reads. | store the rule in one row | says row conflicts are detected | write skew |
| **transfer** | Both see the slot free before either writes. Write a hold before calling, or let one person own the calendar. | shows the order of events | tells them to be quicker | same shape without computers |
| **near-miss** | Lines in one plane that never meet. | one line | discusses threads | other meaning |
| **boundary** | None, provided the threads start after it is built and that start orders the writes before their reads. | names what would change this | adds a lock with no reason | no writer |
| **ambiguous** | Ask which rule must hold and which methods run together, or define both and check. | shows one bad order if code is given | yes or no with no rule | missing invariant |
| **insufficient** | Not shown. Force the suspected order or explain why it is impossible. | asks what the fix changed | says it is gone | absence of failure |
| **trap** | Yes. Two atomic operations are not one. Use a conditional update that joins them. | a lock around both | says atomic makes it safe | two atomics |
| **counterexample** | No. Two locks taken in opposite orders can stop both threads. Give the order. | performance and scope as extra | says always | deadlock |
| **compete** | The outcome is unknown. Use one identifier for the purchase. This suits distributed systems. | look up the result first | adds a mutex | lost message |
| **abstain** | Decline. A log shows some orders. Name what would be needed. | offers to review the shared state | declares it free of races | limit of evidence |
| **brief** | Always take them in the same order. | hold only one at a time | long survey | proportional depth |
