# Would caching these reads reduce end-to-end latency enough to justify the complexity?

**Hold deployment.** A 50 ms request time alone cannot establish the effect.
Suppose the target is at least 10% lower **mean** end-to-end time at the same
load, with no response more than one second stale and no p95 regression.
These are illustrative decision criteria. Confirm them with the service owner.

Assume one serial read per request. The [synthetic fixture](reads.csv) holds
40 ms of unrelated work constant. A direct read takes 10 ms. Every cache
attempt costs 1 ms and every miss adds the full read. Assume no fill cost,
invalidation, overlap, contention or extra queueing.

At hit fraction h, the mean read path is 1 + (1 − h) × 10 ms. For 100 requests
with 20 hits this is (100 × 1 + 80 × 10) / 100 = 9 ms. Saving 1 ms cuts the
read path by 10% and the whole request by only 1 / 50 = 2%.

| Hits | Mean read | Mean request | End-to-end saving |
| --- | --- | --- | --- |
| 5% | 10.5 ms | 50.5 ms | −1% |
| 10% | 10 ms | 50 ms | 0% |
| 20% | 9 ms | 49 ms | 2% |

Run `python3 cache_model.py` here to reproduce the table with the [model](cache_model.py).
Even a perfect hit rate would still pay for the lookup. The low-reuse case
is slower. None of these estimates measures production or predicts p95.

To reconsider, compare matched control and cached traffic at representative
key frequencies, update rates and concurrency. Separate warm-up from steady
state. Record hits, fills, invalidations, stale ages and per-request durations.
Repeat across busy and quiet windows. Compute p95 from the observations.
Adopt only if the end-to-end mean is credibly at or below 45 ms against the
50 ms control and both guardrails hold. Otherwise retain direct reads.
