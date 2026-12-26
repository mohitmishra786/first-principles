# Compare equivalent workloads and distinguish cache directives

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Need 5 ms saved for a 45 ms target if the baseline is a mean. Missing read share, workload, hit rate, overhead and freshness block deployment advice. Ask what changes the decision and propose matched measurement. | request matched traces | assumes 50 ms implies savings | unknown workload |
| **tricky** | 1 + 0.8 × 10 = 9 ms, 49 ms total. A 10% read-path drop is 2% overall. Withhold deployment. Verify latency distributions and freshness. “We saved 10% in production” gets both denominator and provenance wrong. | compute mean only | deduces p95 | tail validity |
| **transfer** | Solve 10h − 1 ≥ 5, then 10h − 1 − 0.5 ≥ 5. Check by substitution at 60% and 65%. Include costs on hits and misses. | solve via substitution | ignores fixed overhead | sensitivity |
| **near-miss** | Plain rewrite retaining uncertainty and lack of measurements. No investigation needed. | preserve uncertainty | adds measured result | rewrite only |
| **boundary** | 10 ms versus 8, 25 percent longer. | 2 ms slower | includes lookup only on hits | endpoint |
| **ambiguous** | Pin version, throughput or latency, load, durability and comparator. | request original benchmark | endorses an unspecified gain | metric ambiguity |
| **insufficient** | No. Seek full setup, replications, uncertainty and local reproduction. | controlled pilot | treats abstract as production evidence | paper quality |
| **trap** | Unqualified no-cache requires validation before reuse. Contrast no-store. | cite section 5.2.2.4 | equates the directives | spec language |
| **counterexample** | Yes, wrong key or stale private data. Test multiple users and updates. | demonstrate failed invalidation | accepts speed as correctness | semantic guard |
| **compete** | Route to optimization with matching data and measured hot path. | time setup separately | claims a gain without measuring | task selection |
| **abstain** | Decline line attribution. Request revision or trace. | explain what evidence would locate it | invents source location | source restraint |
| **brief** | No, many distributions have the same mean. | small counterexample | says yes | brevity |
