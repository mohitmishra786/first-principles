---
name: first-principles-concurrency
description: Reason about threads, async tasks or transactions that share state by finding an order of steps that breaks a rule. Use for races, locks, deadlocks, atomics, lost updates and isolation levels. Skip messages between machines that can be lost and tracing single threaded code.
---

# Which order breaks the rule?

1. Name the shared state, everyone who reads or writes it and the rule that must always hold. If nothing is shared or nobody writes, stop.
2. Split each operation into the steps others can see between. A check followed by an action is two steps. So is reading a value and storing its replacement. An `await` or a lock release is a place where others run.
3. Look for one legal order that breaks the rule and write it as a numbered timeline. In code with a data race, do not assume that others see writes in source order, or at all. Use the language's memory model.
4. Repair in this order. Stop sharing. Give the state one owner. Make the whole check and action one indivisible step, with one lock covering everything the rule mentions, a conditional update or a database constraint.
5. Check that work still finishes. Take several locks in one global order. Do not hold a lock while waiting for something that needs it. Recheck a condition after waking.
6. Test by forcing the bad order with a barrier or a controlled schedule. Many clean runs do not show that the order is impossible.

Try the [two withdrawals](examples/guide.md), [every order](examples/demo.py) and [two rules that fail differently](examples/experiment.py). Use the [decision guide](references/decisions.md) for transactions, atomics and async code.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
