# Can one uploader clear the outage?

Assume a sensor continuously produces 6 MB/s. A 50 s network outage leaves 300 MB pending. Recovery must finish within 75 s after service resumes. Each independent connection can sustain 8 MB/s, with a shared upstream limit of 20 MB/s. Use decimal payload units.

A single connection clears only 2 MB/s after new arrivals. It needs 150 s. The minimum aggregate rate is 6 + 300/75 = 10 MB/s. Use two parallel uploads from a single spool. With 16 MB/s they drain in 30 s. If the upstream limit falls to 9, adding more connections cannot meet the target.

For best effort use a bounded memory spool. If acknowledged samples must survive process restarts, durably append before acknowledging, reserve more than 300 MB for overhead and reject or slow producers before exhaustion. Keep chunks until remote commit. Retry by stable chunk ID with receiver deduplication. A local disk alone cannot cover machine loss. Assume independent chunks can arrive out of order.

Run `python3 demo.py` here to reproduce the [ideal estimates](demo.py). Then test the real design with continuous input, a timed outage, a restart and a lost acknowledgement. Compare committed IDs, high-water bytes and time to zero backlog. Lower observed throughput would change the sizing.
