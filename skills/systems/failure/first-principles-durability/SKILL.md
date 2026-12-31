---
name: first-principles-durability
description: Work out which data survives a crash at every step of a write. Use for saving files safely, fsync, atomic replacement, write-ahead logs, recovery, backups and database durability settings. Skip lost network replies and designing a schema.
---

# What is left if it stops here?

1. State the promise. After the user sees “saved”, what must survive a program crash, a power loss, a lost disk and a mistaken delete? Each needs a different protection.
2. Follow the bytes through the program's buffer, the kernel, the device's cache, the stable medium and a second copy. A write that returned has usually reached only the kernel.
3. Stop the plan after every step. Between two syncs, assume that any combination of the pending changes reached the disk, in any order, and that one may be half written.
4. Make every stopping point recoverable. Write a new copy or a log record, sync it, then switch with one atomic step and sync what holds the switch. Say “saved” only after that.
5. On restart, detect an incomplete record by its length and checksum. Make replay safe to run twice. If a sync fails, stop trusting the data in memory. Calling it again may report success for data that was lost.
6. Test by stopping at every point and reopening. A backup counts once someone has restored it.

Try the [settings file](examples/guide.md), [every crash point](examples/demo.py) and the [torn log](examples/experiment.py). Use the [decision guide](references/decisions.md) to match a promise to a protection and to weigh its cost.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
