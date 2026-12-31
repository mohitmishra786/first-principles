from itertools import product

from demo import obvious, window_max

assert window_max([4, 2, 2, 1, 3], 3) == [4, 2, 3]
assert window_max([], 2) == window_max([1], 2) == []
# Every short input over three values, including ties and reversed order.
for size in range(7):
    for values in product(range(3), repeat=size):
        for width in range(1, 5):
            assert window_max(list(values), width) == obvious(list(values), width)


class Counted(list):
    reads = 0

    def __getitem__(self, i):
        Counted.reads += 1
        return super().__getitem__(i)


# Work stays proportional to the input even when the window is wide.
values = Counted(range(200, 0, -1))
window_max(values, 100)
assert Counted.reads < 4 * len(values)
try:
    window_max([1], 0)
except ValueError:
    pass
else:
    raise AssertionError("accepted an empty window")
