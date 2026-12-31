# The same reads in two orders

A grid has 8 rows of 8 values, stored row by row. Memory moves in blocks of 4 values, and the cache holds 4 blocks. These sizes are small and invented so you can count on paper. Every program below reads each value once.

**Row by row.** The first read brings a block, and the next three values are already there. 64 reads need 16 blocks.

**Column by column.** Each step jumps 8 values ahead, into a different block. One column touches 8 blocks and the cache holds 4, so a block is gone before the next column needs it. All 64 reads bring a block. The program does the same work and moves four times as much memory.

**Now give the cache 8 blocks.** A whole column's blocks fit. The next three columns find them waiting, and the column order needs 16 blocks as well. The slow order was slow only for that combination of stride and cache.

This explains two common surprises. A small test shows no difference between the orders. The same code slows down suddenly when the data grows past a cache level.

**Layout is decided separately.** [The C file](layout.c) holds the same three fields in two orders. Padding makes one of them larger. Compile it for your own target and print the sizes there.

Run `python3 demo.py`, then `cc -std=c17 layout.c -o layout && ./layout`. Real processors also fetch ahead and have several cache levels, so confirm with a measurement.
