# What would change our minds?

An engineer should be able to predict what a small change does and check the
prediction independently. A fluent answer might describe a pointer as a
reference to the caller's variable and conflate two different writes. This is
a hypothesis. No independent baseline has been collected.

The language rules constrain the answer. Directory depth and local files
constrain discovery and copying. We chose Markdown, Python's standard library
and direct compiler calls to keep reading free of setup and checking offline.
One leaf gives a routing description, a short decision procedure and an example
to try. Scripts earn their place by checking something prose could get wrong.
Review criteria live separately so the candidate cannot read the key.

Before writing each example, define a prediction, a contrasting case and an
observation that would overturn the answer. Check the copied example and a
different input. For humans, compare correct decisions and critical mistakes,
then count irrelevant activations, excess detail and time to a usable answer
in matched trials. A passing program alone says nothing about improvement.

## C

Can the caller observe a change after an aliased swap? Two valid pointers,
a temporary and one extra call suffice. A different final value or a caller
pointer redirected by assigning the parameter would contradict the model.
Use C17 with warnings as our reproducible setting.

The run produced the same final pair (7, 2) after both calls. A program that
skips a self-swap would print the same thing. We therefore kept the read/write
trace, and tested a separate pair of ordered stores that leaves 5. That makes
the second store observable. The parameter reassignment test also left the
caller's pointer unchanged. A negative output fixture guards against treating
compilation alone as success. The first reporting test exposed phantom empty
groups created during lookup. Reading missing groups without inserting them
keeps absent observations distinct from paired results.
