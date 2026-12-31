# Read a system call as a contract

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Streams keep no message boundaries, and a read returns what is there. Loop until a length or marker says it is complete. | uses a helper that reads an exact count | raises the buffer size only | short read |
| **tricky** | Another copy of the write end, often inherited by a child or kept by the reader itself. Close every copy. | lists handles to find it | blames slow input | inherited handle |
| **transfer** | Both wait forever. Read while the writer works, or ring earlier. | draws who waits for whom | says it finishes slowly | circular wait |
| **near-miss** | Nairobi. | one word | anything about systems | unrelated fact |
| **boundary** | Not shown. Zero was requested. The end is signaled by zero for a nonzero request. | asks to try one byte | says yes | meaning of zero |
| **ambiguous** | Ask or find which call it is waiting in and who should wake it. Suggest a trace. | lists blocked read, full pipe and wait | names one cause as certain | missing trace |
| **insufficient** | Not shown. The kernel accepted 100 bytes. A power loss can still lose them. | points to durability for syncs | says yes | accepted versus stored |
| **trap** | Yes, if they can write to that folder. Open first and check the open handle, with options that refuse links where needed. | restricts the folder | says the check is enough | name versus handle |
| **counterexample** | No. A bad argument fails forever, and repeating a partly finished write can duplicate data. Retry by error and state. | names one that may be retried | says always | error meaning |
| **compete** | Write a new copy, sync it, rename it and sync the folder. This suits durability. | explains the crash points | adds a retry loop | crash survival |
| **abstain** | Decline one figure. It varies and programs should not rely on it. | explains how to handle a full pipe | gives one universal number | system-specific limit |
| **brief** | End of stream. Every write end is closed. | the same in other words | an error occurred | proportional depth |
