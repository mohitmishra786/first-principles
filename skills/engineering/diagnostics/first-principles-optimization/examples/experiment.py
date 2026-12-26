from fractions import Fraction


def saving(n, every):
    builds = (n + every - 1) // every
    return 3 * n - 12 * builds


assert saving(4, 100) == 0
assert saving(5, 100) > 0
assert all(saving(n, 3) < 0 for n in range(1, 101))
remaining = Fraction(3, 5) + Fraction(2, 5) / 3
assert 1 / remaining == Fraction(15, 11)
print("Single build wins from five queries. Refresh every three loses.")
