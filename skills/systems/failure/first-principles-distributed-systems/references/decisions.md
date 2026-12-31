# Choose a guarantee and its price

## Say what a client may see

| Promise | A test that could fail it | Usual price |
| --- | --- | --- |
| A confirmed write is not lost | Confirm, stop a machine, read | Waiting for a second copy |
| I see my own writes | Write, then read through another machine | Sending the reader to an up-to-date copy |
| Everyone sees one order of events | Two clients compare what they saw | Coordination on every write |
| Copies agree eventually | Stop writing, wait, compare | Old reads, and a rule for conflicts |

Different operations can make different promises. A product description may be a little old. The last seat may not be sold twice.

## When the network splits

Machines on each side cannot tell a split from a crash on the other side. Gilbert and Lynch [prove](https://doi.org/10.1145/564585.564601) that a service cannot guarantee both consistency and availability when messages may be lost. The choice applies during the split. If both sides accept writes, decide now how conflicts are resolved. “Latest time wins” silently drops the other write.

## Retries

Retry only when a repeat is safe and the failure may pass. Set a total time limit that is passed to the next service, wait a random and growing interval, and stop when most attempts fail. The [experiment](../examples/experiment.py) shows three layers with three tries each sending 27 calls to a service that is already down. Amazon's article on [timeouts, retries and backoff](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter) explains why side effects need idempotency before they can be retried.

## Work taken from a queue

A worker that finds “started” by someone else knows only that. Acknowledging the job may lose it, because the other worker can stop before it finishes. Doing the job again may repeat it, because the other worker can stop just after. The [experiment](../examples/experiment.py) shows that neither rule is right in both histories. Leave the job in the queue while the claim is active. Once it expires, ask the receiver what happened, or send again with the same identifier if the receiver honors it. If neither is possible, choose between a missing and a repeated effect. A claim that deletes itself on expiry hides this decision and always repeats.

## Leaders and locks

A lease ends by time, and a paused program does not notice. When it wakes, it may still act. Give each new holder a higher number and let the resource reject lower ones. Kleppmann works through this in [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html). Overlapping groups alone do not order two writes that happen at once, so real replication also needs versions and a rule for unfinished writes. Use an established implementation for agreement.

## Do you need this?

Each extra machine adds failures that one machine does not have. Reasons to accept them are surviving the loss of a machine, serving distant users or exceeding what one machine can do. Write down which one applies.
