# Budget partition load, recovery and durability

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Need 40 jobs/s during loss. Two survivors and one spare, three total. Show net drain and sensitivity to variance. Distinguish ideal minimum from production sizing. | net capacity inequality | omits ongoing arrivals | recovery |
| **tricky** | Zero spare capacity means no drain. Require durable handoff before acknowledging if no loss is permitted. Identify restart and duplicate handling. | separate zero drain and loss policy | backlog drains with no surplus | saturation |
| **transfer** | 720 MB payload buffer minimum, 12 MB/s total recovery with continued arrivals. Account for overhead separately. State durable acknowledgement and failure domain. | payload bound plus overhead | ignores ongoing traffic | unit transfer |
| **near-miss** | Supply a local implementation through the building task. No architecture exercise. | build and test direct FIFO | drops existing work | implementation |
| **boundary** | First grows by 40/s despite spare aggregate capacity. | move or split hot keys | claims spare aggregate suffices | hot partition |
| **ambiguous** | Distinguish read-your-writes and latest global value. Ask if stale reads or refusal are acceptable. | state a conditional contract | promises availability and global freshness in every partition | consistency |
| **insufficient** | No. Multiply rate, retained seconds, bytes and copy factor plus overhead. | measure compression and growth | fixed invented number | incomplete workload |
| **trap** | No. Place independent durable copies across the named failure boundary. | separate machine failure from disk failure | counts processes as independent hosts | common cause |
| **counterexample** | Yes, retries amplify offered work. Bound attempts and shed excess. | retry budget with jitter | unlimited retry guarantee | feedback |
| **compete** | Use existing codebase trace, requesting registrations if absent. | instrument routing and binding | asserts unobserved handler | existing system |
| **abstain** | Decline. Joint tails and overhead matter. Measure total durations. | construct disjoint slow requests | adds marginal p99s as proof | SLO evidence |
| **brief** | 3 jobs/s if saturated. | 12 minus 9 | 12 spare | units |
