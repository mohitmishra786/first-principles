# Dependencies, tests and honest estimates

## Is this dependency real?

Ask what the later step reads from the earlier one. “We always design before talking to users” names no output, so the two can swap or overlap. Code that needs a finished file format does name one. Agreeing on the format early turns one long chain into two shorter ones that run side by side, and adds the risk that the agreement changes.

The [longest chain](../examples/demo.py) assumes unlimited people. Two steps that need the same person run one after the other even without a dependency. Add that person as a constraint and recompute.

## Which test goes first?

If tests are independent and any failure ends the plan, order them by cost divided by the chance of failing. The [experiment](../examples/experiment.py) compares that rule with every possible order. The rule breaks when one test needs another's output, when tests share a cause or when a failure only delays the plan. The chances are judgments, so check whether a plausible change to them alters the first step.

## Estimate from finished work

Find several similar jobs and compare their planned and actual durations. Use the spread as the starting range, then adjust for a named difference. Adding up imagined steps tends to miss waiting, rework and approvals. Studies of the planning fallacy found that people focused on how the current plan should unfold and gave little weight to past experience.

When a deadline is fixed, change the scope or the risk accepted. Changing only the estimate leaves the same work.

## When work keeps slipping

Look at the last few slips before writing a new schedule. The same cause twice belongs in the plan as a step or a limit. If the finished state moved, the plan did not slip and the agreement changed. Replan when a tested belief turns out false, a one-way step is due or the longest chain moves.

Buehler, Griffin and Ross, [Exploring the planning fallacy](https://doi.org/10.1037/0022-3514.67.3.366), report five studies of completion estimates. Their optimistic bias disappeared in one study when people connected relevant past experience to the prediction. The tasks were short personal and academic ones, so treat the size of the effect on large projects as open.
