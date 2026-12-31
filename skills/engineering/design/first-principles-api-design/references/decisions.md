# Promises, errors and versions

## What counts as part of the interface?

Anything a caller can observe. Order of results, wording of messages, timing and rounding all qualify once someone depends on them. [Hyrum's Law](https://www.hyrumslaw.com/) states that with enough users, every observable behavior will be depended on by somebody, whatever the contract says. If results have no promised order, returning them in varying order early makes the missing promise visible.

## Errors

| The caller can | Tell them |
| --- | --- |
| Fix the request | Which field, what was expected |
| Try again later | That it is temporary, and how long to wait |
| Do nothing | That it is permanent, and whom to contact with what reference |
| Not know if it happened | How to look up the result or repeat safely |

Give programs a stable code and give people a readable message. Do not leak internal details or secrets. The last row matters after a timeout. An operation that costs money needs a request identifier, so a repeat returns the first result.

## Paging and other lists

Counting positions fails when the list changes between calls, as the [experiment](../examples/experiment.py) shows. Continue from a marker taken from the last item, over a stable and unique order. If two items can share a time, add an identifier to break the tie. Set a maximum size from the first version, because adding a limit later breaks callers who expected everything.

## Versions

Prefer additions that old callers can ignore. A new required input breaks them, so give it a default that keeps the old behavior. Put a version number on changes that cannot be made compatible, and remember that each live version must be run and fixed. Measure use before removal. Silence after an announcement does not show that nobody depends on it.

Google's [AIP-180](https://google.aip.dev/180) lists compatible and breaking changes for its APIs. It allows new enum values with cautions about how existing code handles them. Liskov and Wing's [behavioral notion of subtyping](https://doi.org/10.1145/197320.197383) requires that properties proved about the original still hold for its replacement. Parnas, [On the criteria to be used in decomposing systems into modules](https://doi.org/10.1145/361598.361623), compares two decompositions of one system and shows why the criteria matter.
