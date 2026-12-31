---
name: first-principles-system-design
description: Choose a system architecture under throughput, recovery, consistency and failure constraints. Skip local implementation requests and existing call traces.
---

# What must survive, and how fast must it recover?

Start with the externally visible contract. Define the unit of work, arrival pattern, latency or recovery target, acknowledgement point, allowed loss and failure domain. Clarify an unknown if it changes the architecture.

1. Sketch the shortest data path with one owner per state transition. Identify the bottleneck. Convert rates to common units. During an outage accumulate the excess arrivals. After restoration subtract ongoing demand from sustainable capacity before estimating recovery.
2. Derive a lower bound. Test the next smaller design under the same peak and failure conditions. Check downstream limits, skew, backpressure and overload behavior. A fluid estimate cannot guarantee tail latency.
3. Walk one accepted item through crash and retry. If loss matters, persist before acknowledging in storage that survives the named failure. Explain deduplication, ordering and how partial writes are recovered.
4. Return the simplest viable design, assumptions, explicit trade-off and a load or failure test that could overturn it. Stop when the boundary for adding complexity is clear.

See the [recovery design](examples/guide.md) and [capacity model](examples/demo.py).

For skewed load or failure-domain requirements, check per-partition budgets and what each acknowledgement survives. [Decision guide](references/decisions.md) · [Experiment](examples/experiment.py).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
