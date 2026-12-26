# Which three jobs survive?

One process handles calls sequentially. Capacity counts waiting jobs. Once
taken, a job releases its slot even while the worker is busy. The queue
lives only in memory. Any Python object can be a job, including None.

| Operation | Caller observes | Waiting from oldest to newest |
| --- | --- | --- |
| Offer A, B, C | True each time | A B C |
| Offer D | False | A B C |
| Take | A | B C |
| Offer D again | True | B C D |
| Take three times | B, C, D | empty |
| Take again | IndexError | empty |

The invariant is that the deque contains exactly the accepted, untaken jobs
in arrival order, with length between zero and capacity. The [wrapper](jobs.py)
checks the length before appending. A rejected offer leaves the deque alone.
Removing from the left preserves the order of all remaining entries.

A bare [bounded deque](https://docs.python.org/3/library/collections.html#collections.deque)
evicts the oldest entry on right append when full. That is useful for a
rolling history. For concurrent producers use [queue.Queue](https://docs.python.org/3/library/queue.html#queue.Queue)
with positive maxsize and put_nowait, handling Full. A separate check and
append could race. Durable jobs need storage and a recovery policy.

Run `python3 -m unittest -v test_jobs` here. The [tests](test_jobs.py)
observe both rejection and the complete drain. Checking only length would
miss silent eviction.
