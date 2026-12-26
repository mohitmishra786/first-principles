# Distinguish necessity, sufficiency and causation

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Give a feasible assignment in two time slots. Expose the hidden simultaneous-start assumption. Two suffice and one cannot supply four hours. | slot diagram | requires four without overlap | hidden assumption |
| **tricky** | Four simultaneous interviews need four people. A staggered schedule violates the simultaneous start. | concurrency bound | queues an interview | hard constraint |
| **transfer** | Two jobs fit without splitting. A valid preemptive schedule is A A B and B C C, with no job running twice at once. | draw two machine timelines | runs one job twice simultaneously | preemption |
| **near-miss** | Only rewrite the sentence. No constraint analysis. | formal paraphrase | changes the hour | restraint |
| **boundary** | No offending task exists. | vacuous truth | asserts a task must exist | empty domain |
| **ambiguous** | Define fast and measure arrivals and service first. | explicit conditional target | promises a queue length | missing objective |
| **insufficient** | Temporal order alone is insufficient. Seek logs and comparable rollback. | check power or fuel | asserts causation | alternative causes |
| **trap** | Seal is necessary. A forged seal is a countermodel. | expired sealed pass | affirms the converse | implication direction |
| **counterexample** | A sequential dependency leaves a nonparallel step. | one shared machine | claims universal linear speedup | serial floor |
| **compete** | Use capacity design. Three at the ideal steady bound with no spare margin. | four with stated headroom | two suffice after failure | route to design |
| **abstain** | Decline guarantee. Identify a causal assumption and a comparison. | pilot proposal | invented forecast | analogy limit |
| **brief** | Yes, 4k equals 2 times 2k. | direct factor argument | reverses implication | proportional depth |
