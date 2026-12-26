from fractions import Fraction


def pooled(groups):
    """Sum extensive quantities over exposure in common units."""
    total = exposure = 0
    for amount, units in groups:
        if units < 0 or (units == 0 and amount != 0):
            raise ValueError("inconsistent exposure")
        total += amount
        exposure += units
    if not exposure:
        raise ValueError("no exposure")
    return Fraction(total, exposure)


if __name__ == "__main__":
    for groups in [[(1, 2), (2, 2)], [(1, 2), (8, 8)], [(3, 1), (3, 3)]]:
        print(groups, pooled(groups))
