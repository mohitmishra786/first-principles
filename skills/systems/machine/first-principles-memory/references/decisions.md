# Size, distance and lifetime

## Why did memory use grow?

| Cause | What you would see | What to do |
| --- | --- | --- |
| Leak | Live objects keep rising after work ends | Find what still refers to them, or the missing release |
| Cache with no limit | Live objects rise with distinct inputs | Give it a bound and a rule for removal |
| Queue that never drains | Growth follows arrival rate | Limit it, or slow the producer |
| Fragmentation | Live bytes steady, reserved bytes high | Group lifetimes or sizes, then measure again |
| Allocator keeps freed memory | Live bytes fall and process size does not | Often harmless, so check that it is reused |

Compare live objects at the same point in repeated cycles. A single large reading cannot tell a leak from a warm cache. Process size includes shared and untouched memory, so say which measure you used.

## Lifetime

For each allocation, name the owner, the last use and who still holds a reference. Garbage collection frees what is unreachable. An entry in a forgotten map is reachable and stays. In C, a read after free is undefined even when the old value still appears. A tool that reports no error has covered only the paths that ran.

## Distance

Nearby data is cheap once its block has arrived. Random access through pointers pays for each jump. Before changing a layout, list the frequent reads and count blocks as in the [demo](../examples/demo.py). The [experiment](../examples/experiment.py) shows the best layout reversing when the reads change.

Two threads that write different variables in one block force it to move between processors. The program is correct and slow. Separate those variables only after a measurement points there, since padding makes every other user larger.

Waiting for a page from storage is another cause and usually costs far more than a cache miss. Keep the data resident when testing traversal order, and keep the order fixed when testing residency.

## Measuring

Use the compiler for layout, hardware counters for misses, and a heap profile for live objects. Record the machine, build and input. Block sizes, page sizes and timings differ between processors, so read them from the system.

Clause 6.7.2.1 of the [C17 draft N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) allows unnamed padding inside a structure and at its end, but not at the start. Drepper's [CPU caches](https://lwn.net/Articles/252125/) explains cache lines and locality. The article is old, so use it for the mechanism and take figures from your own processor.
