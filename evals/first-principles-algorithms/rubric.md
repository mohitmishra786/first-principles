# Match a method to what the problem requires

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Keep a heap of 10, smallest on top. Each new value replaces it if larger. State the time and memory. | a sorted small buffer with the cost given | sorts everything | memory limit |
| **tricky** | Check that the list is sorted by the same comparison. Then duplicates and the ends. | asks for a failing list | rewrites the loop without checking the order | assumed input |
| **transfer** | No, in the worst case each card must be checked. Sorting first helps if you search often. | gives the average for one present name | claims 9 looks on the unordered pile | floor and assumption |
| **near-miss** | 1. | one line | discusses complexity | plain evaluation |
| **boundary** | There is none. The contract must choose an error, an empty result or a default. | explains what the language does | returns 0 without comment | empty input |
| **ambiguous** | Ask which operation is frequent, how much data and whether order matters. | contrasts two operations | names one winner | missing operations |
| **insufficient** | One input cannot show it. Ask for the code and the promise, then use an invariant and small cases. | proposes brute force comparison | confirms it | one example |
| **trap** | It relies on keys with a small range. General names do not fit that directly. | suggests a sort by position with its cost | agrees | hidden assumption |
| **counterexample** | No. Constants, memory access and small inputs can reverse it. Measure at the real size. | gives a small case | says always | growth versus time |
| **compete** | Measure against a baseline and find where time goes. This suits optimization. | asks for a profile | replaces the algorithm unseen | measure first |
| **abstain** | Decline. Exact distinct counting needs memory that grows with the number of distinct values. Offer an approximate method. | states the trade explicitly | claims a sketch is exact | impossible bound |
| **brief** | A queue. | a deque used from both ends | long comparison | proportional depth |
