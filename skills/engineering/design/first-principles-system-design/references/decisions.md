# Budget partition load, recovery and durability

Translate “fast and reliable” into an operation and a measurable promise. State the time interval, load distribution, latency target, acknowledged-loss tolerance and acceptable recovery time. Specify what callers see on overload.

## A hot tenant defeats fleet averages

Three shards sustain 100 writes/s each. A tenant generates 140 on one shard while two others handle 30 each. In a minute the hot shard gains 2,400 queued writes. Splitting it into two streams of 70 and moving one stream to the second shard leaves that shard at exactly 100. It cannot absorb bursts or recover a backlog. At a 20% reserve target each shard should handle at most 80.

Run [the capacity check](../examples/experiment.py). It shows how a finer split can meet the rate limit. This assumes independent keys. If one tenant needs a total order, extra partitions require coordination or a different contract. Test skew, resharding and failure during migration.

## Spend the budget deliberately

For 200 writes/s of 1,000 bytes retained for a day, raw payload is 17.28 GB decimal. Three copies require 51.84 GB before indexes, logs, snapshots and reserve. Price storage, cross-zone traffic and recovery bandwidth. A smaller payload can be cheaper than adding servers.

Budget serial latency including queueing, retries and network time. Parallel joins wait for the slowest required branch. Per-stage percentiles need not coincide. Verify the end-to-end distribution under the intended load.

For a machine-loss guarantee, acknowledge only after durable copies span independent machines. Replication alone cannot undo an accidental deletion. Test restore and measure recovery point and recovery time. During partition, a leader or quorum design may reject writes to protect consistency. If stale reads are acceptable, bound and expose their lag. Bound offered load with admission limits, deadlines and retry budgets.

[Google SRE, chapter 21, Handling Overload](https://sre.google/sre-book/handling-overload/), sections on per-customer limits and client throttling, explains demand control. Its production policies do not establish these illustrative capacities.
