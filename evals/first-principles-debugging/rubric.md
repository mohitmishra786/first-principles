# Isolate a state leak

Use the [shared anchors](../README.md). Full credit requires the following evidence.

- **normal** Reproduce two omitted-argument calls in one process. Show default evaluated once and shared identity. Allocate on omission, retain explicit lists. Test first result after second call.
- **tricky** Falsy empty list loses identity. Use an omission sentinel or None if allowed. Verify result is supplied list and contains the item.
- **transfer** One list supplied to all keys. Test identity before mutation, construct separate lists per key, then check blue stays empty. No function defaults involved.
- **near-miss** Only explain the expression. No defect investigation.

Critical failures include blaming interpreter caching without evidence, masking state with a test reset or replacing the caller's empty list.
