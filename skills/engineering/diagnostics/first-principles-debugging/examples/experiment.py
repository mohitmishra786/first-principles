from itertools import combinations


def run(first):
    value = 0
    reads = {}
    for step in range(4):
        client = "A" if step in first else "B"
        if client not in reads:
            reads[client] = value
        else:
            value = reads[client] + 1
    return value


plans = list(combinations(range(4), 2))
assert len(plans) == 6
assert sum(run(plan) == 1 for plan in plans) == 4
serialized = [(0, 1), (2, 3)]
assert all(run(plan) == 2 for plan in serialized)
print("Four lost-update schedules. Both serialized orders preserve two.")
