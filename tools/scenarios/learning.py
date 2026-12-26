from fractions import Fraction
from demo import pooled

assert pooled([(1, 2), (2, 2)]) == Fraction(3, 4)
assert pooled([(1, 2), (8, 8)]) == Fraction(9, 10)
assert pooled([(1, 2), (9, 10)]) == Fraction(5, 6)
assert pooled([(0, 0), (7, 10)]) == Fraction(7, 10)
assert pooled([(60, 2), (60, 1)]) == 40
assert pooled([(30, 1), (60, 1)]) == 45
for bad in [[], [(0, 0)], [(2, 0)], [(1, -1)]]:
    try:
        pooled(bad)
    except ValueError:
        continue
    raise AssertionError(bad)
