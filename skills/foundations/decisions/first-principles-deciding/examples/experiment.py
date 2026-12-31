"""When is it worth paying to learn more before choosing?"""
from fractions import Fraction as F


def average(option, chance):
    good, bad = option
    return chance * good + (1 - chance) * bad


def choose(options, chance, survivable):
    """Drop outcomes the owner cannot absorb, then compare averages."""
    allowed = {k: v for k, v in options.items() if min(v) >= survivable}
    return max(allowed, key=lambda k: average(allowed[k], chance))


def worth_knowing(options, chance):
    """Most that a perfect answer could be worth before choosing."""
    informed = (chance * max(v[0] for v in options.values())
                + (1 - chance) * max(v[1] for v in options.values()))
    return informed - max(average(v, chance) for v in options.values())


chance = F(7, 10)
risky = {"launch": (100, -150), "wait": (0, 0)}
assert choose(risky, chance, survivable=-200) == "launch"
assert worth_knowing(risky, chance) == 45
# If launching wins either way, no answer can change the choice.
mild = {"launch": (100, 10), "wait": (0, 0)}
assert worth_knowing(mild, chance) == 0
# The average still favors launching. An owner who cannot lose 150 must wait.
assert average(risky["launch"], chance) > average(risky["wait"], chance)
assert choose(risky, chance, survivable=-100) == "wait"
print("Pay for a test only when a possible result changes the choice.")
