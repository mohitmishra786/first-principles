from fractions import Fraction

assert Fraction(60 + 60, 1 + 3) == 30
assert (60 + 20) // 2 * 4 != 120
assert Fraction(6 + 4, 20 + 80) == Fraction(1, 10)
# Two independent servers over the same two minutes.
assert Fraction(60 + 40, 2) == 50
print("30 requests/min, 10% errors, 50 requests/min across simultaneous servers")
