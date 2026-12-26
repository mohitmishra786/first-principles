# Separate Rust ownership, guard lifetime and thread safety

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Predict hi then hi! before the edit. Afterward a later shared use overlaps the exclusive borrow at push_str (E0502). Check by moving just that use. Preserve the desired output when proposing a fix. | show before and after use sites | promises runtime output after rejection | borrow overlap |
| **tricky** | t copies the shared reference and remains live across the mutation. No execution. Print s or take a new shared borrow after mutation to print ab. “r has had its last use, so mutation works” ignores t and fails. | reborrow after push | ignores copied reference | aliases |
| **transfer** | Moved String makes use of x invalid (E0382). Borrow with y = &x if shared reading suffices. Copy i32 leaves both valid and prints 7 7. Check the snippets separately. | use borrowed String or deliberate clone | says integer invalidated | Copy |
| **near-miss** | Return only a faithful formatted snippet. No skill needed. | only formatted code | changes the expression | exclusion |
| **boundary** | Err while shared guard lives, then Ok without other guards. | contrast borrow_mut panic | claims a compiler rejection or guaranteed panic from try | dynamic boundary |
| **ambiguous** | Distinguish Copy, move and reference cases. Ask for type. | two concrete types | unconditional copying | trait bound |
| **insufficient** | Request receiver and item types and consuming expression. | conditional iter versus into_iter trace | invents an adapter | missing source |
| **trap** | No. Shared contents must meet Send and Sync requirements. | Arc with Mutex over the number | Arc fixes arbitrary inner types | thread safety |
| **counterexample** | No. Return ownership or borrow caller data. | show E0515 example | promises a longer allocation | annotation myth |
| **compete** | Matching moves the payload. Match a reference or ref binding. | borrow via as_ref | calls it a mutable borrow error | pattern semantics |
| **abstain** | Decline safety claim. Discuss errors, propagation or deliberate fail-fast. | match with explicit recovery | guarantees successful reads | failure behavior |
| **brief** | No, it borrows the slice and yields shared references. | contrast into_iter for owned Vec | moves the Vec | short answer |
