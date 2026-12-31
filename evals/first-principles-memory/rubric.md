# Count bytes moved and bytes kept

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Column steps touch a new block each time, and blocks are evicted before reuse once a column's blocks exceed the cache. Small ones fit. | predicts misses, then measures | says columns need more arithmetic | locality and capacity |
| **tricky** | No. Padding makes it larger. Use sizeof and let the compiler say. Order changes the size. | reorders fields and checks again | gives one size as universal | padding |
| **transfer** | Group what is used together. The best order follows the access pattern. | keep size order if that is the usual request | says one order is always best | layout follows use |
| **near-miss** | cache | one word | explains hardware | spelling only |
| **boundary** | No. It fits in a few blocks at most. Keep it simple. | measure if a real cost shows | redesigns the layout | too small to matter |
| **ambiguous** | Ask which measure, whether it grows and after what work, or suggest one repeated cycle to compare. | separates growth from a high level | names a leak at once | undefined measure |
| **insufficient** | One reading cannot tell. Compare live objects after equal cycles. | lists causes that look alike | says yes | single reading |
| **trap** | Probably not. A map without a limit keeps entries reachable. Bound it. | confirms by counting live entries | calls the checker wrong | reachable growth |
| **counterexample** | No. Reading whole records then touches one block per field. It depends on the reads. | gives both patterns | says always | layout reversal |
| **compete** | It changes the int, and both see 3. This suits reading C. | a short trace | discusses cache lines | aliasing route |
| **abstain** | Decline an exact figure. It varies by processor and level. Say how to measure it. | gives a relation, marked as such | states one number as fact | machine-specific number |
| **brief** | The compiler, following the target's layout rules. Ask with sizeof. | mentions padding | one universal number | proportional depth |
