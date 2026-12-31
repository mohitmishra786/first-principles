"""Order tests that can each end the plan, so failure is cheap to discover."""
from fractions import Fraction as F
from itertools import permutations


def expected_cost(order, tests):
    """Average spend before stopping. A later test runs only if earlier ones pass."""
    spend, still_going = F(0), F(1)
    for name in order:
        cost, chance_of_failing = tests[name]
        spend += still_going * cost
        still_going *= 1 - chance_of_failing
    return spend


def best(tests):
    return min(permutations(tests), key=lambda order: expected_cost(order, tests))


def by_ratio(tests):
    return tuple(sorted(tests, key=lambda n: F(tests[n][0]) / tests[n][1]))


tests = {"load old dates": (1, F(1, 5)), "vendor signs": (6, F(1, 2)), "speed": (4, F(1, 10))}
assert best(tests) == by_ratio(tests) == ("load old dates", "vendor signs", "speed")
# The likeliest failure is not always first. Here it costs too much to start with.
assert max(tests, key=lambda n: tests[n][1]) == "vendor signs"
# Nor is the cheapest test. This one can hardly fail, so it teaches little.
dull = {"logo": (1, F(1, 100)), "vendor signs": (6, F(1, 2))}
assert best(dull) == by_ratio(dull) == ("vendor signs", "logo")
print("Start with the lowest cost per chance of ending the plan.")
