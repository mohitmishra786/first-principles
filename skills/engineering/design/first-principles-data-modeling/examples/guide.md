# Three flags, four real states

An order table has `paid`, `shipped` and `cancelled`, each true or false. That allows eight combinations. The shop recognizes four.

| State | What must be known |
| --- | --- |
| placed | nothing more |
| paid | when it was paid |
| shipped | when it was paid and when it was shipped |
| cancelled | nothing more in this shop |

The other four combinations include “shipped but not paid”. Each will appear one day through a retry, a manual fix or a new program. Every reader then has to guess what it means.

Store one status and require the dates that go with it. The [demo](demo.py) places the rule in the database, so a script that skips the application still cannot store a shipped order without a payment date.

**A rule that looks right and is not.** The check `status <> 'shipped' OR shipped_at >= paid_at` accepts a shipped order with no dates. Comparing with a missing value gives “unknown”, and SQL lets a check pass unless it is false. The rule must also require the dates.

**Change the business.** The shop starts to ship before payment for known customers. “Shipped but not paid” is now valid. The rule was a fact about the business, so it changes with a decision, a migration and a test.

Run `python3 demo.py`. It uses a temporary database in memory.
