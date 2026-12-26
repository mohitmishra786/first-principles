# Build a bounded handoff that counts unfinished jobs

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Runnable FIFO with three waiting slots, explicit full result, defined empty behavior and single-worker assumptions. Reject D, drain A B C. Verify order and retention. A bounded deque append on its own would discard A. | standard queue with explicit rejection | silent eviction | accepted work |
| **tricky** | After accepting None reject a second item, return None as data, distinguish empty, then accept a new item. Test nonpositive or invalid capacity. No locking needed for sequential calls. | distinct exception for empty | confuses None with empty | sentinel |
| **transfer** | With eviction required, bounded deque append is suitable. Test that A B C D drain as B C D. | manual evict before append | keeps rejected oldest | changed contract |
| **near-miss** | Explain eviction of 1, leaving 2 3 4. No build or extra code. | describe the resulting deque | reverses order | explain only |
| **boundary** | Validate first. Zero selects unbounded Python Queue. | raise ValueError explicitly | zero is a hard bound | library semantics |
| **ambiguous** | Ask or state both contracts. Take releases waiting slots, completion releases outstanding slots. | document one explicit interpretation | claims both policies identical | capacity semantics |
| **insufficient** | Need payload sizes and overhead. Require a byte budget. | reject oversize jobs | asserts memory bound from count | resource unit |
| **trap** | Use put_nowait and catch Full. | lock check and update together | relies on a snapshot | atomicity |
| **counterexample** | Crash between return and persist loses it. Commit before acknowledgement. | durable broker confirms | guarantees survival | failure order |
| **compete** | Route to design, identify loss and latency requirements. | compare failure domains | claims a local deque is durable | design boundary |
| **abstain** | Withhold guarantee. Need durable recovery and idempotent effects. | transactional boundary with scoped evidence | equates dequeue with delivery | unsafe promise |
| **brief** | Return a documented failure or raise a defined exception. | typed rejection result | silent eviction | API clarity |
