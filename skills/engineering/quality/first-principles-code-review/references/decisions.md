# Review exceptional exits, resource ownership and compatibility

First reconstruct the old observable contract. Include errors, resource release, ordering and public names. A change can be intentional while still requiring migration. Ask which consumers must continue to work.

## What happens after the failing call?

A patch replaces a finally block with close after write. When write succeeds, both versions release the handle. When write raises, only the original does. Run [the failing-writer probe](../examples/experiment.py). It distinguishes the intended write failure from an unrelated exception and checks the close count.

A useful finding names the changed function, the reachable failure and the consequence. For example, “In proposed, write can raise before close runs. Repeated failures leave owned handles open. Restore guaranteed cleanup and test the failure branch.” If a caller owns the handle, closing it here might instead be the regression. If close also fails, verify which exception the caller should observe.

## Other paths that pass the happy test

- Replaying the same call twice may duplicate work if a check and insert are split. Trace two competing callers. Verify the transaction or unique constraint before asserting a race.
- A required parameter rename breaks keyword callers even with identical positional behavior. Check old data, wire formats, defaults and rolling deployment order.
- Separate code added by the patch from preexisting defects. Test a witness on both versions. Prefer one focused test that would fail before the repair over broad coverage claims.
- Flag maintainability when complexity obscures a real invariant or leaves inconsistent updates. Omit personal formatting preferences and speculative rewrites. If evidence is missing, say exactly what remains unverified.

[Google Engineering Practices, What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), current functionality, complexity and tests sections, describes review practice. [Python 3.12 §8.4.4](https://docs.python.org/3.12/reference/compound_stmts.html#finally-clause) establishes finally behavior. The example assumes an owned, synchronous resource.
