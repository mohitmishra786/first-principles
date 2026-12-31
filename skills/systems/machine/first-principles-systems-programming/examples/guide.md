# One message, two reads

A program sends `hello world` to another through a pipe, in two writes. The reader asks for up to 100 bytes and receives `hello `. Nothing failed.

A pipe carries a stream of bytes and keeps no record of where each write ended. The read returned what was there. If both writes had landed first, one read would have returned everything. The code that reads once and assumes a full message works on a quiet machine and fails on a busy one.

**The repair** needs a rule for where a message ends. Send its length first or end it with a marker, then read until you have that much. [`read_exact`](demo.py) loops on the count and treats an early end as an error, so half a message is never mistaken for a whole one.

**The end that never comes.** A reader that wants everything waits for a read of zero bytes. That arrives when every copy of the write end is closed. A child process that inherited a copy keeps the pipe open, even if it never writes. The reader waits, and the program that wrote the data has long finished. [The experiment](experiment.py) shows this with real pipes.

**The full pipe.** A child writes a large report while its parent waits for it to exit before reading. The pipe fills, the child waits for space, and the parent waits for the child. Small reports never show the problem. Read while the child runs, then wait for it.

Run `python3 demo.py` on Linux or macOS.
