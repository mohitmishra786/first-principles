# Force a failing interleaving and test the repair

Start with a symptom and an invariant. Two successful deposits of one unit into an initially empty counter should leave two. A final count of one could mean a missing request, duplicate rejection, or two reads of the same previous value.

## Make timing a controlled input

Log an attempt ID, old value, write and completion for each operation. Two completions rule out a missing attempt in the model. Two reads of zero followed by writes of one distinguish a lost update. Compare a serialized run with the same inputs.

Run [the scheduled trace](../examples/experiment.py) with Python 3. It enumerates the six order-preserving interleavings of two reads and writes. Four lose a unit. This is a count of possible traces in a model, not an estimate of production probability. The two serialized orders are the passing control. They show the old code can succeed, not that it is fixed. The repaired version writes only if the value still matches its read, and otherwise reads again. It keeps both units under all six orders, including the four that failed.

In a service, test the suspect code with a barrier after both unprotected reads. For a locking fix, place the starting barrier outside the critical section to avoid deadlocking the test. Verify both clients finish and state is correct. A process-local lock cannot protect independent processes. Consider a database atomic update and check the affected row count.

## When the failure vanishes

Record build, seed, environment, concurrency, trials and observation window. Compare instrumentation enabled and disabled. Logging can serialize a race. Avoid attaching sensitive payloads to traces. A timeout or sleep that hides the symptom leaves the invariant unprotected. Add a regression forcing the old failure and a control showing ordinary success.

[Google SRE, chapter 12, Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/) covers hypothesis tests and controlled changes. [Python 3.12 asyncio Lock](https://docs.python.org/3.12/library/asyncio-sync.html#lock) describes exclusive task access, without thread or process safety.
