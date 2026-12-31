# Reason from the messages a machine has received

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | The first may have succeeded. Send one identifier per shipment with every attempt, stored with the label. | look up by identifier before repeating | raises the timeout only | lost reply |
| **tricky** | No. 2 plus 3 is not more than 5, so the groups can miss each other. Use 3 and 3, or another pair above 5. | also mentions versions to pick the latest | says a majority read is enough | overlap |
| **transfer** | No. The message or the reply may be lost or late. Agree beforehand what silence means, or use another channel. | separates the cases | treats silence as no | unknown outcome |
| **near-miss** | fig, pear, banana | one line | discusses ordering guarantees | ordinary sorting |
| **boundary** | None. One machine and a restore meet the need. Name what would change that. | asks how long an outage may last | recommends a cluster | no need |
| **ambiguous** | Ask what a client must never see, and give two possible promises to choose from. | proposes a test for each | picks a product | undefined word |
| **insufficient** | Not shown. Clocks differ. Use a cause between the events or a known error bound. | suggests numbers from one source | says yes | clock order |
| **trap** | It may have paused and not know. The resource must reject its older number. | explains the timeline | says yes | stale leader |
| **counterexample** | No. Under overload they add traffic, and at several layers they multiply. Limit them and retry at one layer. | gives the multiplication | says always | retry amplification |
| **compete** | Join the check and the set in one step or lock. This suits concurrency. | compare and swap | proposes a quorum | shared memory |
| **abstain** | Decline all three together. Ask which operations may refuse or be stale during a split. | offers a choice per operation | promises all | impossibility |
| **brief** | Nothing. It may or may not have happened. | the same in other words | that it failed | proportional depth |
