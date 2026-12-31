---
name: first-principles-reading-c
description: Explain or predict C behavior from code, especially pointer targets, lifetime, aliasing and writes. Skip formatting-only tasks.
---

# Read the C abstract machine

Start with the requested prediction and the smallest relevant snippet. Infer the
reader's level. Ask about a missing declaration, input or dialect only if it
changes the result. State necessary assumptions briefly.

1. Name each live object, initial value and pointer target. Use symbolic names.
   Check bounds, lifetime, initialization before reads, writable storage and
   any aliasing promises such as `restrict` before predicting a value.
2. Trace the relevant expressions in sequence. Arguments provide values to
   parameters. Distinguish assignment to a pointer from a store to its target.
   When targets coincide, update one shared state. See the [swap trace](examples/trace.md)
   and [runnable example](examples/swap.c).
3. Separate what C guarantees from a compiler choice or a single observed run.
   If behavior is undefined, stop the prediction at the first violation and
   show a defined alternative. If multiple results are permitted, explain why.
4. Check the conclusion with a distinguishing input or assertion. Report what
   ran and the dialect, or label a prediction. A successful run cannot prove
   defined behavior.

For a direct question, lead with the result and decisive store. Use a table
only if it helps track changing targets. For a learner show a short trace
and, if useful, vary one target. Stop once the requested outcome and its
limits are clear.

For arrays, structs, allocation or build failures, separate portable rules from target-specific evidence. [Decision guide](references/decisions.md) · [Experiment](examples/buffer.c).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
