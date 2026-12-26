# Why is zero in the log?

In [demo.py](demo.py), the question is which readings reach a probe before the first alarm. The left operand of `and` filters missing readings. The right operand appends to the log before testing the threshold.

| Input | Probe log after the test | Control |
| --- | --- | --- |
| None | [] | Skip probe |
| 0 | [0] | Below limit |
| 5 | [0, 5] | Return index 2 |
| 9 | unchanged | Never fetched |

With limit 6 the same iterator reaches 9 and returns index 3. With no alarm, the return is None even if the log has entries. Testing `if value` would skip zero as well. Run `python3 demo.py` here.

The [Python expression rules](https://docs.python.org/3/reference/expressions.html#boolean-operations) specify short-circuit evaluation. The log is an observable effect of this particular probe.
