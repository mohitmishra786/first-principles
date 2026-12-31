---
name: first-principles-distributed-systems
description: Reason about machines that talk over a network where messages and machines can fail. Use for timeouts, retries, idempotency, ordering, replication, failover, quorums and consistency questions. Skip threads sharing memory and sizing capacity without failures.
---

# What can this machine know?

1. Give each machine only the messages it has received. A timeout tells the caller nothing about whether the work happened.
2. State the guarantee as something a client could observe, such as “after a confirmed save, every later read shows it”. The word “consistent” alone is not testable.
3. Walk through the exchange. At each message, lose it, delay it and deliver it twice. After each step, stop a machine and bring it back.
4. Make a repeat harmless. The caller picks one identifier per intention, and the receiver stores it together with the effect. A “started” record does not say how the work ended, even after its claim expires. Limit retries, spread them out and retry at one layer only.
5. Allow one decision maker at a time. Overlapping majorities prevent two winners. An old leader may not know that it lost, so the resource itself must refuse outdated orders. Do not order events by clocks on different machines without a known error bound.
6. When machines cannot reach each other, choose between refusing and answering with possibly old data. Say which, for each operation.
7. If one machine and a good backup meet the need, use that. Otherwise, inject these failures in a test before relying on the design.

Try the [payment with no answer](examples/guide.md), the [lost messages](examples/demo.py) and [votes, old leaders and retries](examples/experiment.py). Use the [decision guide](references/decisions.md) to choose a guarantee and to handle a partition.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
