# Reporting a security concern

Use a private channel for exposed credentials, unexpected file access,
unsafe commands, untrusted dependencies or an installation that copies
sensitive files. Never put a suspected secret in an issue, pull request,
commit, screenshot or workflow log. Do not open a public issue or pull
request for a sensitive finding.

## Contact the maintainer

If the repository offers **Security → Report a vulnerability**, use that
form. Otherwise contact Mohit Mishra privately using the author email on
a verified maintainer commit. Start with the affected revision and a brief
description of the impact. Agree on a private channel before exchanging
any sensitive details.

Include the affected skill or tool, operating system, client version,
expected behavior and the smallest safe reproduction using invented data.
Describe what you observed and any temporary workaround. Avoid testing
against other people's projects or accounts.

## When a credential is exposed

Notify its owner immediately so they can revoke or rotate it. Removing
a line in a new commit leaves earlier copies in history. Coordinate any
history cleanup privately with the repository owner.

## Running examples

Review the downloaded files before executing them. The test runner builds
and runs code in temporary directories with your account's permissions.
Use an isolated environment without credentials for unfamiliar contributions.
The current `main` branch is the starting point for fixes; contributors use
the branch and pull request workflow in [CONTRIBUTING.md](CONTRIBUTING.md).
No stable release or response deadline has been announced.
