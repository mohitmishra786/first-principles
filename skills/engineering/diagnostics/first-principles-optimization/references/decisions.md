# Measure amortization, memory trade-offs and speedup limits

Profile a representative request before changing code. Separate wall time, CPU time and waiting. A CPU sample identifies frequently executing paths. It can miss time blocked on storage. Look at request traces for I/O, queue delay and lock contention. At saturation, compare offered and completed requests, errors and latency distributions.

## What speed is possible?

Suppose parsing consumes 40% of a serial request. Tripling parsing speed leaves 0.6 + 0.4/3 of total time. Speedup is about 1.36× and cannot exceed 1/0.6 even with free parsing. This fixed-work argument assumes unchanged remaining work and no overlap. A shifted bottleneck or faster arrival rate can change queueing.

For q identical lookups, compare build + q × probe + maintenance with q × scan. A nonpositive per-query saving cannot pay for positive setup. Run [the crossover experiment](../examples/experiment.py). Add a refresh every three queries and predict whether the index ever pays for itself.

## Measure the cost moved elsewhere

A scan is linear in items inspected. Hash membership is typically constant time with well-distributed hashes but construction, collisions and memory locality matter. Count allocations and peak live bytes while both representations exist. Profile memory separately to avoid charging instrumentation only to one arm. CPU caches and allocator reuse can reverse a small result. Include invalidation if indexed values change.

Record dataset shape, warm-up, runtime, sample count, order and per-trial results. Verify exact outputs and errors before timing. A faster median with more rejected requests may be a regression. Set a latency and memory guardrail before rollout and compare matched traffic windows.

[Python 3.12 timeit](https://docs.python.org/3.12/library/timeit.html), Timer.timeit and repeat, documents excluded setup and default garbage collection behavior. The bundled benchmark instead uses elapsed time around complete calls. [Amdahl, Validity of the single processor approach to achieving large scale computing capabilities](https://api.crossref.org/works/10.1145/1465482.1465560), 1967, DOI 10.1145/1465482.1465560, is the historical reference. The link verifies bibliographic metadata only. The fixed-work bound above follows directly from the two time fractions.
