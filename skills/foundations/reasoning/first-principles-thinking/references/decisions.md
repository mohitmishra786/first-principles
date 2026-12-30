# Distinguish necessity, sufficiency and causation

Start with one yes/no claim. Write P for the proposed condition and Q for the goal. “P is necessary” means Q implies P. Disprove it with Q and no P. “P is sufficient” means P implies Q. Disprove that with P and no Q. A definition fixes what counts, while an observation tests a particular instance.

## Reconstruct a capacity decision

Four independent items each need one reviewer for an hour. All are ready now and due in two hours. Four hours of work divided by two hours per person gives a lower bound of two reviewers.

Two interchangeable reviewers suffice. Interchangeability is optional. If only A can handle items 1 and 2 and only B can handle 3 and 4, assign A the first pair and B the second. That schedule proves an upper bound of two. If item 3 instead requires A, three required hours exceed A’s two available hours even though total capacity is unchanged.

Break the work into prerequisites, interchangeable tasks and serial bottlenecks. Remove one assumed constraint at a time, then rebuild a feasible schedule. A bound rules out cheaper schedules only under the stated model. One failed heuristic rules out nothing. With two flexible items listed before two that need A, always picking the less busy reviewer overloads A. Giving B both flexible items works. The [experiment](../examples/experiment.py) checks all assignments for the small instance.

## When a pattern suggests a cause

A shorter queue after a layout change could reflect quieter hours. An airport analogy suggests pooling, but shared eligibility and service distributions must carry over. Compare equivalent demand windows or randomize lanes when feasible. Name a disconfirming observation such as no change at matched load. Skip this analysis for a request to look up a definition.

If item 3 can now go to either reviewer, predict whether two suffice before enumerating again.

[Theorem Proving in Lean 4, Propositions and Proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/) describes implication and modus ponens in Lean 4. Logical validity alone cannot establish causal premises.
