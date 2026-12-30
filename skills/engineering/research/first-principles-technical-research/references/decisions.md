# Compare equivalent workloads and distinguish cache directives

Start with a claim whose failure would change the decision. Separate an obligation in a specification, behavior of one build, and a statistical estimate for one workload.

## Does validation make a local hit free?

Read RFC 9111 §5.2.2.4 for the unqualified no-cache response directive. It permits storage subject to the other rules, but reuse requires forwarding for validation and a successful response. No-store prohibits storage, though §5.2.2.3 says a cache that implements must-understand should ignore no-store when both appear and it understands the status code. A shared cache must also respect private. A storage hit can therefore still incur network latency. Model validation cost separately.

The [experiment](../examples/experiment.py) constructs two distributions with equal means. Run it with Python 3. The chosen nearest-rank p95 changes even though the original mean-only criterion predicts a tie. Try varying the number of slow requests across five. Record the percentile convention.

## From paper to deployment

Extract the exact claim, data selection, denominator, comparator, excluded failures, uncertainty and hardware from the methods and figures. Distinguish asymptotic work from latency. An algorithm that saves comparisons may increase data movement.

Pin the implementation revision, flags and effective configuration. Follow the cache key, freshness test and validator branch. Cite stable symbols and verify which path executed using request IDs or counters. A source branch may be unreachable in the deployed configuration.

Compare equivalent freshness, correctness, resource limits and concurrency. Alternate matched trials with controlled hit distributions, separate cold starts and include timeouts. Report raw units, between-run variation, warm-up policy and where results fail to reproduce. Recheck a second workload before generalizing. Reject a faster alternative that violates a hard constraint.

[RFC 9111, HTTP Caching, June 2022](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2.4), §§4.3 and 5.2.2.3–7 define response semantics, not observed performance. [Google Benchmark User Guide](https://google.github.io/benchmark/user_guide.html), current warm-up and repetitions sections, explains experimental controls. A microbenchmark cannot establish a service SLO.
