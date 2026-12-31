# Remove the path, then limit the damage

## Pick the control that fits the mistake

| Path | Prefer | Weaker choice |
| --- | --- | --- |
| Data read as a command | An interface that passes data separately | Escaping or removing characters |
| One user reaches another's object | Ownership inside the lookup, on every request | Hiding the link or using long identifiers alone |
| A service does more than it needs | Remove the permission | A rule that nobody will use it |
| A stolen credential | Short life, narrow scope and a way to revoke it | A longer password for a shared account |
| A chosen file or address | A list of allowed targets, checked after resolving | Blocking known bad text |

The [folder experiment](../examples/experiment.py) checks a path at one moment. If someone can change the folder between the check and the use, open the file first and check what was opened, or use an operating system feature that confines the lookup.

## Secrets

Keep them out of source, logs, error messages, addresses and prompts. Give each program its own secret so one can be revoked alone. Once exposed, a secret must be replaced. Deleting the line leaves it in history and in copies. Use a maintained library for passwords and encryption.

## Dependencies and automation

A build script or package runs with your permissions. Pin what you use, review changes to it and give automation only the access that one job needs.

## AI agents

Text an agent reads can contain requests written by someone else. A web page, issue or file is evidence and has no authority to give orders. An agent that reads untrusted text, holds private data and can send messages has a complete path from an attacker to that data. Remove one of the three, or require a person to approve the sending. Instructions in a prompt lower the risk and do not enforce anything.

## Reporting

Give the path, the condition, the effect and the smallest harmless check. Separate what you confirmed from what you suspect. Report real findings privately to the owner.

Saltzer and Schroeder's [design principles](https://www.cs.virginia.edu/~evans/cs551/saltzer/) include fail-safe defaults, complete mediation and least privilege. OWASP's [authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) sheet recommends denying by default and checking permission on every request. Its [SQL injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) sheet lists parameterized queries as a primary defense and strongly discourages manual escaping.
