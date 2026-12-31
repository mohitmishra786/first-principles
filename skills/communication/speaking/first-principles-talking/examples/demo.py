"""Compare splitting every issue with trading whole issues.

Points only rank what each person prefers. They are not a measure of feeling.
"""
from fractions import Fraction
from itertools import product

DIFFERENT = {"no cooking": (2, 8), "no cleaning": (8, 2)}
SAME = {"no cooking": (2, 2), "no cleaning": (8, 8)}


def split_everything(issues):
    return tuple(Fraction(sum(value[i] for value in issues.values()), 2) for i in (0, 1))


def better_trades(issues):
    """Whole-issue allocations that beat an even split for both people."""
    half = split_everything(issues)
    found = {}
    for owners in product((0, 1), repeat=len(issues)):
        gain = [0, 0]
        for owner, value in zip(owners, issues.values()):
            gain[owner] += value[owner]
        if gain[0] > half[0] and gain[1] > half[1]:
            found[owners] = tuple(gain)
    return found


if __name__ == "__main__":
    for name, issues in (("different priorities", DIFFERENT), ("same priorities", SAME)):
        trades = list(better_trades(issues).values())
        print(f"{name}: split gives {', '.join(map(str, split_everything(issues)))};",
              f"better trades {trades or 'none'}")
