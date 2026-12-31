---
name: first-principles-planning
description: Order a project so the belief most likely to sink it is tested before the expensive work. Use for plans, roadmaps, estimates, migrations and work that keeps slipping. Skip single-step tasks and choosing between fixed options.
---

# What could sink this, and how do we learn it first?

1. Describe the finished state as something a person can check. Work backward and ask what must exist just before it.
2. Separate real dependencies from habitual order. A real one consumes the other step's output. The longest chain of real dependencies limits the finish date, and extra people cannot shorten it.
3. List what must be true for the plan to work. For each belief, ask how likely it is to be wrong and how much work would be lost. Put the cheapest test that could end the plan before the work that depends on it.
4. Cut the rest into slices that each leave something usable and checkable. Put a rollback or an explicit approval before any step that cannot be undone.
5. Estimate from similar finished work, including its delays. Give a range and what it leaves out. If there is no comparable work, say so and estimate only up to the next test.
6. End with the next action, its owner, what will exist afterwards and the signal that means replan.

Try the [data move](examples/guide.md), the [longest chain](examples/demo.py) and the [order of tests](examples/experiment.py). Use the [decision guide](references/decisions.md) when an estimate is disputed or work keeps slipping.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
