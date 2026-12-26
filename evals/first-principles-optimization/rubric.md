# Measure amortization, memory trade-offs and speedup limits

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Validate ordered booleans including duplicate queries. Include conversion, distribution and memory. Compare repeated matched workloads, units, spread and crossover. Mark missing timings as unverified. | operation counts plus reproducible timing script | excludes required setup | baseline validity |
| **tricky** | One early hit may beat building an index. Reproduce that workload and include setup per call. Avoid universal claims. | measure one early hit | generalizes miss batch | distribution shift |
| **transfer** | 34 ms, 15% reduction, about 1.18 times throughput under serial assumptions. With conversion 41 ms, 2.5% slower by time. Verify end to end. | compute 34 and 41 ms | reports component speedup as total | fixed costs |
| **near-miss** | Resolve correctness first through debugging. No timing claim. | identify wrong final index and test first | optimizes wrong output | debug route |
| **boundary** | Tie at four, win at five assuming no maintenance. | show 3q greater than 12 | calls four a win | strict threshold |
| **ambiguous** | Define end-to-end latency percentile and representative load with failures. | measure useful task completion | uses CPU alone as user latency | metric choice |
| **insufficient** | No. Repeat matched inputs and characterize variation. | paired replay | declares statistical certainty | measurement noise |
| **trap** | Time becomes 75 percent, speedup 4/3. | show 100 to 75 | promises 2x | Amdahl bound |
| **counterexample** | Yes. Waiting to fill a batch delays sparse arrivals. | compare queue wait and per-item work | asserts both must improve | metric trade-off |
| **compete** | Route to technical evidence and match durability, load and hardware. | replication plan | endorses migration from headline | research boundary |
| **abstain** | Decline exact number. Need distinct count, types, interpreter, overlapping lifetimes and measurement. | outline peak profiling | invents byte count | memory attribution |
| **brief** | No. Another path or queueing can dominate. | give a blocking I/O counterexample | guarantees tail gains | brief response |
