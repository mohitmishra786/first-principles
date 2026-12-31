---
name: first-principles-memory
description: Explain how data layout, alignment, locality and lifetime decide what a program moves, keeps and may still access. Use for struct layout, cache behavior, traversal order, allocation, leaks and memory growth. Skip tracing C pointers and general speedups with no memory question.
---

# Which bytes move, and which stay?

1. Separate three amounts. The bytes the program needs, the bytes the machine moves to get them, and the bytes that stay reserved afterwards.
2. For layout, ask the compiler for the target you ship. Print sizes and offsets. Padding keeps each field aligned, so field order changes the size. Never send a raw struct to another machine or version.
3. For speed, remember that memory moves in fixed blocks. Count the distinct blocks touched by the real access order, and compare them with what the cache can hold. Read the block and cache sizes from the machine.
4. Change one thing at a time. Traversal order, total size and page residency are different causes. Two threads writing neighboring fields can share a block and slow each other.
5. For growth, find what keeps each object reachable and when it was last useful. Separate a leak, a cache with no limit, fragmentation and an allocator that keeps freed memory.
6. Predict a size, a miss count or an object count before changing code. Then measure it on the target. Keep the rule, and treat the number as belonging to that machine.

Try the [two traversals](examples/guide.md), the [block counter](examples/demo.py), the [layout reversal](examples/experiment.py) and the [C struct](examples/layout.c). Use the [decision guide](references/decisions.md) for growth, lifetimes and measuring.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
