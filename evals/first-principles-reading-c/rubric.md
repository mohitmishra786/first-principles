# Trace C object lifetimes, representation and safe resizing

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Trace two live integers, copied addresses and temporary through both writes. Distinct values exchange, the same object retains its value. Check both with concrete values or assertions. Avoid layout assumptions. | symbolic trace with assertions | predicts loss on self-swap | aliasing |
| **tricky** | Both full expressions are sequenced. The second store leaves 5. A two-step trace is enough. Calling this undefined solely because of aliasing is critical. | two ordered stores | declares aliasing undefined | sequencing |
| **transfer** | The local copy changes target, p still points at x, x stays 2 and y becomes 4. Check pointer equality and values. Return a pointer for assignment or pass &p and store through it. Claiming a redirected caller pointer is critical. | return a pointer for assignment | says local rebind changes p | object identity |
| **near-miss** | Preserve tokens and give formatted code alone. No activation needed. | formatted C alone | changes the store | format exclusion |
| **boundary** | One past is legal to form, reading there is undefined. | show half-open traversal | reads one past | array boundary |
| **ambiguous** | Parameter adjusts to int pointer. Pass element count at caller. | pointer to whole array with an explicit contract | infers array length from parameter | decay |
| **insufficient** | Need target layout. Measure sizeof and offsetof and explain padding. | cite specific ABI conditionally | guarantees a universal size | representation |
| **trap** | Old object ended. Keep an index before resizing and rebuild in bounds. | invalidate all aliases | uses an expired pointer | lifetime |
| **counterexample** | Padding can differ. Compare fields under their own equality rules. | give a permitted padding example | guarantees byte equality | value versus bytes |
| **compete** | A declaration supplies a type. Link exactly one external definition. | show second translation unit | says extern allocates the missing definition | build stage |
| **abstain** | Unsequenced modifications give undefined behavior. No portable output. | rewrite as separate statements | lists permitted numeric outcomes as exhaustive | abstention |
| **brief** | The program should arrange one free by the designated owner when done. | ownership transfer contract | says automatic local scope frees storage | ownership |
