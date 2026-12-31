from fractions import Fraction

from demo import BUY, RENT, tie, total

assert tie(RENT, BUY) == 10
assert total(RENT, 10) == total(BUY, 10) == 300
assert tie(RENT, (120, 6)) == 5
# A cost both options carry cannot move the tie.
assert tie((50, 30), (290, 6)) == 10
# The same cost on one side alone does move it.
assert tie(RENT, (290, 6)) == Fraction(290, 24)
# Equal running costs, or one option cheaper throughout, never tie.
assert tie((0, 5), (10, 5)) is None
assert tie((0, 5), (10, 6)) is None
# Transfer to a phone plan compared by gigabytes.
assert tie((20, 0), (5, 3)) == 5
