"""Count block loads for an order of reads. Sizes are in values, not bytes.

The cache evicts the block used longest ago. Real hardware differs in detail.
"""
from collections import OrderedDict


def loads(addresses, block, slots):
    if block < 1 or slots < 1:
        raise ValueError("block and slots must be positive")
    cache, count = OrderedDict(), 0
    for address in addresses:
        tag = address // block
        if tag in cache:
            cache.move_to_end(tag)
            continue
        count += 1
        cache[tag] = True
        if len(cache) > slots:
            cache.popitem(last=False)
    return count


def by_row(rows, columns):
    return [r * columns + c for r in range(rows) for c in range(columns)]


def by_column(rows, columns):
    return [r * columns + c for c in range(columns) for r in range(rows)]


if __name__ == "__main__":
    for slots in (4, 8):
        print(f"cache of {slots} blocks:",
              "rows", loads(by_row(8, 8), 4, slots),
              "columns", loads(by_column(8, 8), 4, slots))
