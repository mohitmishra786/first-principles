# Build a bounded handoff that counts unfinished jobs

A first implementation should make one promise a caller can test. Write down the inputs, state transitions, output on refusal and cleanup owner. Check the limit's unit. Ten jobs with unbounded payloads can exhaust memory.

## A change in contract changes the representation

Assume one process, several producers and a consumer. A slot must stay occupied until work finishes. A bounded waiting queue alone releases space too soon. Combine a standard Queue for FIFO retrieval with a BoundedSemaphore for unfinished work. A successful reservation consumes a permit, a failed enqueue returns it, and the worker returns it once on completion. Conceptually, available permits plus reservations plus waiting plus active jobs equals capacity. Under concurrency a sequence of observations need not capture a consistent snapshot.

Run [the experiment](../examples/experiment.py) with Python 3. It exercises a capacity of one, an interrupted operation and later reuse. The permit covers failure as a terminal outcome. If a failed item must be retried, transfer responsibility deliberately. Do not release the same permit twice. Test the next contract change by holding the first operation open and attempting a second admission from another producer.

## What the prototype leaves open

Use Queue.put_nowait and catch Full for waiting-only admission. full() is a snapshot and the next operation can race. In Python 3.12 a nonpositive Queue size is unbounded. Validate capacity before construction. Bound the size of payloads or store handles with explicit lifetimes.

When work must survive a crash, choose a durable handoff and an idempotency key before acknowledging. Add shutdown, overload reporting, recovery and reconciliation only against a specified contract. A reusable library wins when its semantics cover these paths with fewer states to maintain.

[Python 3.12 queue, Queue and task tracking](https://docs.python.org/3.12/library/queue.html) covers waiting limits and completion counts. [Threading, BoundedSemaphore](https://docs.python.org/3.12/library/threading.html#threading.BoundedSemaphore) covers over-release. Neither component persists work.
