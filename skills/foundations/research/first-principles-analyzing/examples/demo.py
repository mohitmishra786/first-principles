"""Compare groups overall, within a trait and at one shared mix."""
from fractions import Fraction

# (solved, received) for each ticket type.
A = {"easy": (9, 10), "hard": (45, 90)}
B = {"easy": (72, 90), "hard": (4, 10)}


def overall(group):
    return Fraction(sum(won for won, _ in group.values()), sum(n for _, n in group.values()))


def within(group):
    return {kind: Fraction(won, n) for kind, (won, n) in group.items()}


def at_mix(group, mix):
    """Apply one shared set of weights to the rates inside each type."""
    if set(mix) != set(group) or sum(mix.values()) != 1:
        raise ValueError("the mix must cover every type and add up to one")
    return sum(rate * mix[kind] for kind, rate in within(group).items())


if __name__ == "__main__":
    half = {"easy": Fraction(1, 2), "hard": Fraction(1, 2)}
    for name, group in (("A", A), ("B", B)):
        print(name, "overall", f"{float(overall(group)):.0%}",
              *(f"{kind} {float(rate):.0%}" for kind, rate in within(group).items()),
              "same mix", f"{float(at_mix(group, half)):.0%}")
