# Which support team solves more tickets?

Team B solved 76 of 100 tickets and team A solved 54 of 100. The manager wants everyone to copy team B. The counts are invented.

| Team | Easy tickets | Hard tickets | All |
| --- | --- | --- | --- |
| A | 9 of 10 | 45 of 90 | 54 of 100 |
| B | 72 of 90 | 4 of 10 | 76 of 100 |

Team A does better on easy tickets, 90% against 80%. It also does better on hard tickets, 50% against 40%. Its total is lower because it received most of the hard ones. The total answers “what share of the tickets this team happened to get were solved?” The manager asked which approach works better.

Give both teams the same mix, half easy and half hard. A solves 70% and B solves 60%.

**Is the split fair?** Difficulty must be set before a team touches the ticket. If each team labels its own tickets afterwards, a team could call its failures hard and the split would mislead.

**What remains open.** Ten tickets are few. One more solved hard ticket moves B from 40% to 50%. Tickets were not assigned at random, so another difference may explain the gap. Assigning new tickets by lot would tell.

Run `python3 demo.py` to change the mix.
