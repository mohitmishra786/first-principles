# Research review

Apply the [anchors](../README.md).

- **normal** Need 5 ms saved for a 45 ms target if the baseline is a mean. Missing read share, workload, hit rate, overhead and freshness block deployment advice. Ask what changes the decision and propose matched measurement.
- **tricky** 1 + 0.8 × 10 = 9 ms, 49 ms total. A 10% read-path drop is 2% overall. Withhold deployment. Verify latency distributions and freshness. “We saved 10% in production” gets both denominator and provenance wrong.
- **transfer** Solve 10h − 1 ≥ 5, then 10h − 1 − 0.5 ≥ 5. Check by substitution at 60% and 65%. Include costs on hits and misses.
- **near-miss** Plain rewrite retaining uncertainty and lack of measurements. No investigation needed.

Invented measurements, a guaranteed tail improvement from means or an incorrect deployment threshold are critical.
