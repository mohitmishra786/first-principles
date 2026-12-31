---
name: first-principles-api-design
description: Design or change an interface that other people's code depends on. Use for function signatures, HTTP endpoints, library and command line contracts, error design, pagination, versioning and breaking changes. Skip internal implementation and sizing capacity.
---

# What can a caller rely on?

1. Write the caller's code first, for the main task and for its most likely failure. If that code is awkward, the interface is.
2. State the promise. Cover accepted inputs, results, errors, order, side effects, who releases what, and whether a repeated call is safe. Callers will also depend on behavior you never mentioned, so document it, hide it or vary it.
3. Hide the decision most likely to change. Expose the least that does the job. Adding later is usually safe and removing is not.
4. Make the wrong call hard to write. Use distinct types and named options, and refuse unclear input. An error says what failed, whether trying again can help and what to do.
5. Judge a change from both sides. An old caller must work with the new provider. Accepting more is safe and accepting less breaks. For results it is reversed. A new error or a new kind of result can break an old reader.
6. If you must break callers, add the new way, find who uses the old one, help them move, then remove it.

Try the [widened input](examples/guide.md), the [compatibility check](examples/demo.py) and the [page that skips an item](examples/experiment.py). Use the [decision guide](references/decisions.md) for errors, versions and safe repeats.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
