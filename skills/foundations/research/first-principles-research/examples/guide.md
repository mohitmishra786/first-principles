# How many visitors came in May?

The following invented archive records are the complete evidence for this exercise.

| ID | Excerpt |
| --- | --- |
| A | Gate log, May. Preliminary total 120 entries. |
| B | Bulletin. The gate log A reports 120 entries. |
| C | Gate log correction to A. Two scans were duplicates. May entries total 118. |
| D | Membership desk. May saw 90 distinct cardholders. |

A and B are one observation. C revises A, which also invalidates B as support for the current total. Report **118 entries** citing C. D counts a different population. A cardholder might return and a guest might have no card. Unique visitors remain unknown. Request deduplicated visitor records covering all guests.

Run `python3 demo.py`. The [ledger](demo.py) groups human-coded records for one place and period. Add a separate surviving count of 119 entries. The result should retain both counts. Next, go back to the four records and suppose C had said the 120 counted members instead of entries. A correction to the unit still retires A, so no entries total would survive. The code cannot determine whether sources are truly independent or whether the correction is authentic.
