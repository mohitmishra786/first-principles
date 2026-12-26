# Follow recursive calls, callback targets and exceptional exits

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Return [0,2]. Track the skipped negative, retained zero and early termination. The final 4 is never visited. | trace visited inputs | emits 4 after break | early termination |
| **tricky** | Only [1,0] is logged. False stops consumption. With no input all returns True without logging. | show lazy generator steps | logs the skipped 2 | short circuit |
| **transfer** | The return expression saves the list reference. Cleanup mutates it to [1,3]. Rebinding only the local leaves the saved list [1]. | name the saved reference | claims cleanup never runs | return identity |
| **near-miss** | Delegate to cross-module tracing. A local loop trace cannot locate the writer. | map worker to db.save | claims router writes directly | module boundary |
| **boundary** | Return zero with no recursive call. | base-case diagram | calls total(-1) | recursion base |
| **ambiguous** | Depends on actual callable, input and surrounding handlers. | illustrate conditional outcomes | invents bound handler | indirection |
| **insufficient** | This schedule permits lost update ending at 1. No universal ordering. | show a serialized alternative | guarantees 2 | interleaving |
| **trap** | The return overrides the exception. | show short trace and caution | says ValueError propagates | cleanup override |
| **counterexample** | No. Iteration starts the generator body. | show next call | prints on generator creation | lazy boundary |
| **compete** | Trace ownership and receiver types with Rust-specific rules. | ask for adapter and error spans | all iterators move all inputs | language routing |
| **abstain** | No, negatives move away and deep calls can exceed recursion limits. | show f(-1) failure | guarantees all integers | termination proof |
| **brief** | 5 because or returns the selected operand. | 5 alone | True instead of 5 | operand semantics |
