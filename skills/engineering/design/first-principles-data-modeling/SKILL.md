---
name: first-principles-data-modeling
description: Design records, tables, types or schemas so each fact has one home and invalid states cannot be stored. Use for schema design, duplicated fields, status flags, history, missing values and changing stored data. Skip query tuning and choosing a system architecture.
---

# Can this data contradict itself?

1. Write the facts as sentences about the world, such as “an order has one buyer”. For each thing, decide what identifies it and whether that can change.
2. For each fact, name what determines it and store it there once. A second copy can disagree. Derive it, or record which copy is the source and how the other is rebuilt.
3. Compare the states the design can hold with the states that make sense. Replace a set of flags with one status and the data that status requires. Enforce the rule where every writer passes.
4. Separate “now” from “at that moment”. The current price and the price paid are two facts, even when equal today.
5. Give “unknown”, “none” and “not applicable” different meanings if a reader would act differently. Check how your store treats a missing value inside a rule.
6. To change stored data in use, add the new form, write both, fill in the old rows, compare, move the readers, then remove the old form. Each step must work with the program version before it and after it.

Try the [order flags](examples/guide.md), the [stored rule](examples/demo.py) and the [price that changed the past](examples/experiment.py). Use the [decision guide](references/decisions.md) for copies made on purpose, identity and deletion.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
