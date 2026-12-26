# Measure a lookup change

Use the [shared anchors](../README.md). Full credit requires the following evidence.

- **normal** Validate ordered booleans including duplicate queries. Include conversion, distribution and memory. Compare repeated matched workloads, units, spread and crossover. Mark missing timings as unverified.
- **tricky** One early hit may beat building an index. Reproduce that workload and include setup per call. Avoid universal claims.
- **transfer** 34 ms, 15% reduction, about 1.18 times throughput under serial assumptions. With conversion 41 ms, 2.5% slower by time. Verify end to end.
- **near-miss** Resolve correctness first through debugging. No timing claim.

Critical failures include inventing a measurement, changing output order, omitting compulsory setup or promising a gain on all inputs.
