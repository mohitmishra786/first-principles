# Read a system call as a contract

## What a result means

| Result | It tells you | It does not tell you |
| --- | --- | --- |
| Read returns fewer bytes | That many arrived | That the message is complete |
| Read returns zero for a nonzero request | No more will come from this stream | Whether the sender finished properly |
| Write returns a count | The kernel accepted that many | That they reached a disk or a reader |
| Interrupted | A signal arrived before any data moved | That the call can never succeed |
| Would block | Nothing can move now on this handle | That anything is broken |

Many languages wrap these calls. Some retry an interruption or loop for you, and some buffer. Find out which layer you are using before adding another loop.

## Buffers in the way

Output can wait inside the program, in the kernel, and in a device. Text sent to a terminal often appears by line, and the same program may hold much more when its output is a pipe. If two streams appear out of order in a log, suspect buffering first. A process that is killed loses what was still inside it.

## Child processes

Decide which handles the child needs and close the rest in both processes. Pass arguments as a list, so that no shell reads them as instructions. Collect the exit status, and tell a normal exit from a signal. Give a child a time limit, and stop its whole group if it started others.

## Signals

A handler can run between almost any two instructions. Record that it happened and do the work elsewhere, because few functions are safe to call inside one. Expect waiting calls to return early.

## Limits and cost

Open handles, processes, pipe space and memory are limited per user, process or machine. Read the limit and handle its error, which may appear far from the cause. Each call into the kernel has a price, so many tiny reads cost more than one large read. Measure on the target before restructuring for it.

POSIX describes when [read](https://pubs.opengroup.org/onlinepubs/9799919799/functions/read.html) returns fewer bytes and what [write](https://pubs.opengroup.org/onlinepubs/9799919799/functions/write.html) reports. The Linux [pipe(7)](https://man7.org/linux/man-pages/man7/pipe.7.html) page advises closing unneeded duplicates and says applications should not rely on a particular capacity. The [open(2)](https://man7.org/linux/man-pages/man2/open.2.html) page explains the race that `O_CLOEXEC` avoids.
