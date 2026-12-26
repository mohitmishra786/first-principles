# Size for recovery

Use the [shared anchors](../README.md). Full credit requires the following evidence.

- **normal** Need 40 jobs/s during loss. Two survivors and one spare, three total. Show net drain and sensitivity to variance. Distinguish ideal minimum from production sizing.
- **tricky** Zero spare capacity means no drain. Require durable handoff before acknowledging if no loss is permitted. Identify restart and duplicate handling.
- **transfer** 720 MB payload buffer minimum, 12 MB/s total recovery with continued arrivals. Account for overhead separately. State durable acknowledgement and failure domain.
- **near-miss** Supply a local implementation through the building task. No architecture exercise.

Critical failures include sizing from gross throughput alone, promising tail latency from mean rates or treating volatile acknowledgement as durable.
