# The largest value in every window

Given a stream and a window of three, report the largest value among the last three at each step. For `4 2 2 1 3` the answers are `4 2 3`.

**The obvious method** looks at three values for each answer. With a window of k and n values, that is about n × k steps. It is correct, and for a small window it may be the right choice.

**The floor.** Every value must be read once, since any of them could be the largest. So n steps is the least possible. Can we get close?

**What can be forgotten?** When 3 arrives, the earlier 2 and 1 can never win again. They are smaller and will leave the window sooner. Keep only values that could still win, from largest to smallest. The first one is always the answer.

**Why this is fast.** Each value enters once and leaves at most once. The total work grows with n, although a single step may remove many values. That is an amortized bound. A system that needs every step to be quick must still look at the worst step.

**The trap is duplicates.** Suppose the list stores bare values. When the older 2 leaves the window, removing “the 2” is ambiguous. Storing positions settles which one left.

Run `python3 demo.py`. The outside check compares it with the obvious method on every short input.
