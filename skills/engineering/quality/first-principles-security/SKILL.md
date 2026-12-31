---
name: first-principles-security
description: Find where untrusted input gains authority in a design or change, and choose a control that removes the path. Use for threat modeling, login, permissions, secrets, input handling and defensive security review. Skip ordinary code review with no trust boundary and requests to attack a system.
---

# Who can make this happen?

Work on systems the user owns or may test. Keep checks harmless.

1. Name what needs protecting, from whom, and what that person can already do.
2. Follow data from its origin to each action that has power, such as a query, a file, a payment or a command. Files, headers, stored records, package names and model output can all be controlled by someone else.
3. Where trust changes, ask three questions. Who is this? May they do this to this particular object? Is their data kept apart from instructions? Check at the place that performs the action, on every request.
4. Prefer to remove the path. Drop the permission, use an interface that keeps data separate, and allow known good values. Filtering bad ones fails on the case nobody listed.
5. Assume that control fails. What else can the attacker reach, for how long, and who would notice? Narrow access, shorten its life and record the attempt without recording secrets.
6. Prove it with a request that must be refused, such as another user's record. State what remains exposed. Never call the whole system secure.

Try the [other customer's invoice](examples/guide.md), the [two missing checks](examples/demo.py) and the [folder that only looks inside](examples/experiment.py). Use the [decision guide](references/decisions.md) for secrets, dependencies, AI agents and findings.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
