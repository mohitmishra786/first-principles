---
name: first-principles-analyzing
description: Check what a number, metric, chart or dataset can support before explaining it. Use when a metric moved, two groups differ, an average or percentage is quoted, or an experiment result needs reading. Skip conflicting written sources and code performance tuning.
---

# What does this number really show?

1. Define it. What is counted, in which unit, over which period, divided by what? How does someone enter or leave the group?
2. Check the measurement before the meaning. Look for a changed definition, new logging, late, missing or duplicate rows. Recount a small piece by a different route.
3. Compare like with like. Find the normal variation and a matching earlier period. Split by a trait that differs between the groups and existed before the outcome. Moving items between groups changes each group's average, but does not by itself change the average of everything. Report counts beside rates.
4. Ask who is missing. People who left, failed or were filtered out can carry the answer.
5. List rival explanations, including chance and a measurement change. Give each a prediction the others do not share, then check the cheapest one. Moving together does not establish a cause.
6. Say what the data supports, the strongest reason to doubt it and the next observation. “Cannot tell from this” is a complete answer when true.

Try the [two support teams](examples/guide.md), the [split rates](examples/demo.py) and [every group improves while the total falls](examples/experiment.py). Use the [decision guide](references/decisions.md) before adjusting for a trait or claiming a cause.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
