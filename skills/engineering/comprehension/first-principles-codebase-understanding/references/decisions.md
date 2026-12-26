# Reconstruct persistence boundaries and replay paths

Start from one event ID and record the revision and configuration. Map imports separately from runtime dependencies. A worker may depend on a publisher solely through a schema, a partition key or the name of a topic. Compare documentation with process startup, migrations and observed traces.

## The missing acknowledgement

A worker consumes event 7, records a ledger row and crashes before acknowledging the delivery. Redelivery is possible. The key question is which state change another worker can observe.

```mermaid
sequenceDiagram
    participant Q as Queue
    participant W as Worker
    participant D as Ledger
    Q->>W: Deliver event 7
    W->>D: Commit unique event 7
    Note over W: Crash before acknowledgement
    Q->>W: Deliver event 7 again
    W->>D: Check unique event key
    D-->>W: Already recorded
    W->>Q: Acknowledge
```

Run [the SQLite probe](../examples/experiment.py) with Python 3. The transaction owns the database effect. Rollback before commit permits retry. An existing key prevents a second row after commit. Reusing the same key for a different payload would conceal a conflict. Add a payload comparison when retries must agree.

Use separate observations for publish, delivery attempt, transaction outcome, visibility and acknowledgement. Join on event ID and distinguish attempts. Missing spans can mean lost context or sampling. Verify a known request through the actual configured consumer. Check bypasses such as a cache or a preview handler. The database constraint cannot deduplicate a separate outgoing notification.

[HTTP Semantics, RFC 9110 §15.3.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) defines acceptance. [PostgreSQL 16 §13.2.1](https://www.postgresql.org/docs/16/transaction-iso.html) describes Read Committed snapshots. The local probe illustrates uniqueness and rollback only. It does not simulate broker guarantees or PostgreSQL isolation.
