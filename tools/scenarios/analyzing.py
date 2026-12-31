from fractions import Fraction as F

from demo import A, B, at_mix, overall, within

assert overall(A) < overall(B)
assert all(within(A)[kind] > within(B)[kind] for kind in A)
half = {"easy": F(1, 2), "hard": F(1, 2)}
assert (at_mix(A, half), at_mix(B, half)) == (F(7, 10), F(6, 10))
# Weighting a group by its own mix returns its total.
own = {"easy": F(1, 10), "hard": F(9, 10)}
assert at_mix(A, own) == overall(A)
# Control: equal mixes cannot reverse the comparison.
even_a, even_b = {"x": (9, 10), "y": (5, 10)}, {"x": (8, 10), "y": (4, 10)}
assert overall(even_a) > overall(even_b)
for mix in ({"easy": F(1)}, {"easy": F(1), "hard": F(1)}):
    try:
        at_mix(A, mix)
    except ValueError:
        continue
    raise AssertionError("accepted an incomplete mix")
