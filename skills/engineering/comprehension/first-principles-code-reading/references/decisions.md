# Follow recursive calls, callback targets and exceptional exits

Start with a local contract. Distinguish a return value, mutations visible through aliases, emitted events and exceptions. If the caller supplies a callback, find the binding at the call site. A name alone does not identify its effects.

## Trace a nested operation

A document processor enters a section, visits its child and records an exit in finally. The child callback fails at depth zero. For depth two the pending work consists of three exits. They run from the deepest frame back to the outermost. Statements after the recursive call inside the try are skipped. A new exception in cleanup can replace the active exception, which is normally retained as context in Python.

Run [the trace](../examples/experiment.py) with Python 3. Replace the rejecting callback with one that returns normally. Predict exactly which exit and completion events remain. For a termination argument, find a bounded measure such as the number of unvisited nodes. A graph with cycles needs a visited set or another progress rule.

## Trace only the guaranteed order

For a generator, split the trace at yield and record suspended locals. For an async function, mark where an await could suspend. Identify shared objects reachable by another task. Even a single event loop can change state between a check and a later action. Show two feasible schedules if their results differ. Require synchronization evidence before claiming a single total order.

[Python 3.12 Language Reference, compound statements §8.4.4](https://docs.python.org/3.12/reference/compound_stmts.html#finally-clause) explains cleanup on nonlocal exits. These semantics are language-specific. The example does not predict thread scheduling.
