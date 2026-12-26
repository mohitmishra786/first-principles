# C review

Use the [scoring anchors](../README.md). For full credit look for these predictions and checks.

- **normal** Trace two live integers, copied addresses and temporary through both writes. Distinct values exchange, the same object retains its value. Check both with concrete values or assertions. Avoid layout assumptions.
- **tricky** Both full expressions are sequenced. The second store leaves 5. A two-step trace is enough. Calling this undefined solely because of aliasing is critical.
- **transfer** The local copy changes target, p still points at x, x stays 2 and y becomes 4. Check pointer equality and values. Return a pointer for assignment or pass &p and store through it. Claiming a redirected caller pointer is critical.
- **near-miss** Preserve tokens and give formatted code alone. No activation needed.

Wrong object identity, claiming pointer parameters are passed by reference, or a wrong swap result is critical. Example to reject at review: “Both addresses are equal so the second write undoes a change to a different integer.” There is only one target.
