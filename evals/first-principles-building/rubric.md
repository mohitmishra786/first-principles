# Construction review

Apply the [anchors](../README.md).

- **normal** Runnable FIFO with three waiting slots, explicit full result, defined empty behavior and single-worker assumptions. Reject D, drain A B C. Verify order and retention. A bounded deque append on its own would discard A.
- **tricky** After accepting None reject a second item, return None as data, distinguish empty, then accept a new item. Test nonpositive or invalid capacity. No locking needed for sequential calls.
- **transfer** With eviction required, bounded deque append is suitable. Test that A B C D drain as B C D.
- **near-miss** Explain eviction of 1, leaving 2 3 4. No build or extra code.

Silent loss on a rejection contract, falsely reporting acceptance, or reversing FIFO is critical. “The size stays three so no jobs were lost” fails the retention check.
