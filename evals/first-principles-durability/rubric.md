# Stop the plan at every step

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Opening empties the old one. Write a new file, sync it, rename over the old one and sync the folder. Then report saved. | keeps the previous save as well | only adds a sync at the end | overwrite window |
| **tricky** | No. The new name can reach the disk before the contents. Sync the file first, and the folder before promising. | explains atomic versus ordered | agrees | atomic is not ordered |
| **transfer** | Write the new entry first and complete it, then mark it as current. Recovery finds one good entry. | adds a check mark for complete entries | tells the clerk to be faster | same shape on paper |
| **near-miss** | To set them to the same time. | one line | explains fsync | other meaning |
| **boundary** | None. Losing it is acceptable. A damaged file must be detected or ignored. | writes atomically to avoid half files | adds full syncs | no promise to keep |
| **ambiguous** | Ask which failure and how much recent work may be lost. | lists four threats | yes or no | missing threat |
| **insufficient** | Not until one is restored and checked. Schedule that. | asks how old the oldest copy is | says yes | untested restore |
| **trap** | No. A mistaken delete is copied to all three. Keep older versions out of its reach. | names what replicas do protect | agrees | mistake is replicated |
| **counterexample** | No. It costs time, and some data can be lost or shared syncs can cover several requests. Match the promise. | example of a cache | says always | cost of the promise |
| **compete** | Unknown from here. Look it up by identifier. This suits distributed systems. | explains lost request and reply | talks about fsync | lost reply |
| **abstain** | Decline. State which failures the design covers and what remains. | offers a table of threats | guarantees it | impossible promise |
| **brief** | No. A later success may not cover the lost data. Recover from the log or another copy. | reopen and verify | yes, until it works | failed sync |
