# Orders, visibility and progress

## Three separate questions

| Question | Typical failure | Repair |
| --- | --- | --- |
| Can someone act between my steps? | Check, then act on an old answer | Make both one indivisible step |
| Will others see my write, and in what order? | A flag is seen before the data it announces | A lock, or an atomic operation with the needed ordering |
| Does everyone eventually continue? | Each holds what the other needs | One lock order, or never holding two |

A variable that is updated atomically answers only part of the second question. It does not join two operations. The [demo](../examples/demo.py) assumes each step is visible to all at once, so it covers the first and third questions. Weak memory ordering can add outcomes that no interleaving of source lines shows. In C, C++ and Rust, a data race on ordinary memory is undefined behavior, so do not reason about what the hardware would do.

## Transactions

Ask which rule must hold and which rows it reads. Two transactions that read the same rows and write different ones can both commit under snapshot isolation, as the on-call case in the [experiment](../examples/experiment.py) shows. Locking the row you write does not help, since nobody else writes it. Options are serializable isolation with a retry on failure, locking the rows the rule reads, or storing the rule in one row or constraint.

Isolation names differ between products. Check the documentation for the version in use. PostgreSQL lists [which anomalies each level allows](https://www.postgresql.org/docs/current/transaction-iso.html), including the serialization anomaly that remains possible at repeatable read.

## Async code on one thread

There is no parallel execution, yet other tasks run at every `await`. A check before an `await` and an action after it form two steps. Code between two awaits is not interrupted by tasks on the same loop. Threads and other processes can still interfere.

## Locks

Write down what each lock protects and hold it for every access to that state, including reads. Keep callbacks, network calls and long work outside. A lock inside one process does nothing for a second process or machine. More locks allow more parallel work and create more orders to get wrong, so start with one.

The [Go memory model](https://go.dev/ref/mem) defines a data race and states that race-free programs behave as if all goroutines ran on one processor. Other languages have their own model. Use the one for your language.
