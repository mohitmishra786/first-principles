# Distinguish necessity, sufficiency and causation

Start with one yes/no claim. Write P for the proposed condition and Q for the goal. “P is necessary” means Q implies P. Disprove it with Q and no P. “P is sufficient” means P implies Q. Disprove that with P and no Q. A definition fixes what counts, while an observation tests a particular instance.

## Reconstruct a capacity decision

Suppose two reviewers can each approve one item per hour. Four items must finish in two hours. The work bound is two reviewers. A schedule gives an upper bound of two only if both reviewers can handle every item. If three require the same specialist, that specialist can finish at most two. Count the invariant, one specialist-hour consumed per such item, before summing total capacity.

Break the work into prerequisites, interchangeable tasks and serial bottlenecks. Remove one assumed constraint at a time, then rebuild a feasible schedule. A bound rules out cheaper schedules only under the stated model. The [experiment](../examples/experiment.py) checks all assignments for the small instance.

## When a pattern suggests a cause

A shorter queue after a layout change could reflect quieter hours. An airport analogy suggests pooling, but shared eligibility and service distributions must carry over. Compare equivalent demand windows or randomize lanes when feasible. Name a disconfirming observation such as no change at matched load. Skip this analysis for a request to look up a definition.

Try moving one specialist item to a trained generalist. Predict the minimum staff before enumerating again.

[Theorem Proving in Lean 4, Propositions and Proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/) describes implication and modus ponens in Lean 4. Logical validity alone cannot establish causal premises.
