# When does building an index pay?

One batch supplies 5,000 integer IDs and must return one boolean per query, preserving order and repetitions. Assume the inputs are reusable sequences and the queries are integers too. That second assumption matters. For the query `[1]` a scan returns False, while the set raises TypeError because a list is unhashable. Compare list scans with building a fresh set in every call.

For 400 misses, a scan visits 2,000,000 entries. A set builds from 5,000 entries then does 400 expected constant-time probes. For one hit at the front, scanning stops after one comparison. The set still builds and needs extra space proportional to distinct IDs.

Run `python3 demo.py` here. The [benchmark](demo.py) checks results and warms both functions before seven alternating rounds. Each observation is elapsed milliseconds per batch including setup. Inputs are prepared outside timing. Compare medians and full ranges separately for each distribution. See [perf_counter_ns](https://docs.python.org/3/library/time.html#time.perf_counter_ns).

For this exercise keep the index only for a workload showing at least 20% lower median time with identical output, clear separation and acceptable memory. Reject the change for a single early match if setup dominates. Recheck actual hit positions, memory budget and end-to-end latency before deployment. A reusable index would need a different benchmark and invalidation policy.
