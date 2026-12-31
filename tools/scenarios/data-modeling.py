from itertools import product

from demo import LOOSE, STRICT, accepts

assert accepts(STRICT, "placed") and accepts(STRICT, "paid", 1)
assert accepts(STRICT, "shipped", 1, 3) and accepts(STRICT, "shipped", 2, 2)
# Both rules reject shipping before payment. Only one notices missing dates.
assert not accepts(LOOSE, "shipped", 3, 1) and not accepts(STRICT, "shipped", 3, 1)
assert accepts(LOOSE, "shipped") and not accepts(STRICT, "shipped")
# Of every status and present-or-missing date, exactly four shapes are valid.
shapes = [(s, p, d) for s, p, d in product(
    ("placed", "paid", "shipped", "cancelled"), (None, 1), (None, 1)) if accepts(STRICT, s, p, d)]
assert shapes == [("placed", None, None), ("paid", 1, None), ("shipped", 1, 1),
                  ("cancelled", None, None)]
assert not accepts(STRICT, "refunded")
