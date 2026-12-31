---
name: first-principles-systems-programming
description: Reason about the boundary between a program and the operating system. Use for system calls, files and descriptors, pipes, processes, signals, blocking input and output, buffering and resource limits. Skip data that must survive power loss and messages between machines.
---

# What did the kernel actually promise?

1. Read the contract of the call for your system. What does success mean, what may be partial, and what is true after each error?
2. Believe only what the return value says. A read or write may move fewer bytes than asked, so loop on the count. Zero from a read means the end of the stream. A successful write means the kernel took the bytes. It does not mean that a disk or another program has them.
3. Track every handle. Opening, duplicating and starting a child all create copies. A pipe reader sees the end only when every copy of the write end is closed. Mark handles that children should not inherit.
4. Draw who waits for whom. A full pipe blocks its writer and an empty one blocks its reader. A parent that waits for a child before reading its output can wait forever.
5. A name can point to something else a moment later. Open first, then ask questions of the handle.
6. Trace the calls, compare them with your prediction, and test an interruption, a closed peer and a full buffer. Read limits from the system and never assume their size.

Try the [short read](examples/guide.md), a [complete read](examples/demo.py) and the [end that never comes](examples/experiment.py). Use the [decision guide](references/decisions.md) for signals, buffering, child processes and limits.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
