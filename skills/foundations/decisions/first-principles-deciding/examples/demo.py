"""Find where two linear costs tie. Amounts share one currency and period."""
from fractions import Fraction


def total(option, uses):
    fixed, each = option
    return fixed + each * uses


def tie(a, b):
    """Uses at which both cost the same, or None when that never happens."""
    if a[1] == b[1]:
        return None
    uses = Fraction(b[0] - a[0], a[1] - b[1])
    return uses if uses >= 0 else None


RENT, BUY = (0, 30), (240, 6)

if __name__ == "__main__":
    print("tie in days:", tie(RENT, BUY))
    print("tie with resale:", tie(RENT, (240 - 120, 6)))
    for days in (7, 13):
        print(days, "days:", "rent" if total(RENT, days) < total(BUY, days) else "buy")
