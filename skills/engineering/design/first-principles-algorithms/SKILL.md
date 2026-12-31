---
name: first-principles-algorithms
description: Choose or check an algorithm and data structure from the operations, input limits and invariant a problem requires. Use for complexity questions, searching, ordering, streaming, counting and proving a loop correct. Skip timing a finished implementation and tracing what one routine prints.
---

# What must every solution do?

1. State the input limits, the exact answer wanted and what happens with ties, duplicates, empty input and overflow. Count how often each operation runs.
2. Find a floor. What must be read, stored or told apart by any correct method? A claim below that floor depends on an assumption such as sorted input, a small range or an approximate answer. Name it.
3. Choose the structure that makes the frequent operation cheap. State worst case, average or amortized cost, and what an adversary could send. Include memory.
4. Write the invariant. It holds before the loop, each step keeps it, and at the end it gives the answer. Name the quantity that shrinks, so the loop stops.
5. Compare with a brute force version on every small input, including duplicates and reversed order.
6. Stop at the simplest method that fits the limits. Growth rates ignore constants, so for small inputs measure before adding complexity.

Try the [sliding maximum](examples/guide.md), its [window](examples/demo.py) and the [vote that needs a second pass](examples/experiment.py). Use the [decision guide](references/decisions.md) to match operations to structures and to check a proof.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
