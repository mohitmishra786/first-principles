from itertools import product


def feasible(eligible):
    return any(all(plan.count(person) <= 2 for person in set(plan))
               for plan in product(*eligible))


both = "AB"
assert feasible([both] * 4)
assert feasible(["A", "A", "B", "B"])
assert not feasible(["A", "A", "A", "B"])
assert feasible(["A", "A", both, "B"])
assert not feasible(["A", "A", "A", both])
assert feasible(["A", "A", both, both])
# Sending each job to the less busy person strands the last A here.
assert feasible([both, both, "A", "A"])
assert feasible([])
print("Three specialist jobs exceed two specialist hours.")
