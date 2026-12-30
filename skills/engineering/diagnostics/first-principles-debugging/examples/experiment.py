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


def repaired(first):
    """Write only if the value still matches this client's read, else start over."""
    value = 0
    reads = {}
    turns = ["A" if step in first else "B" for step in range(4)]
    while turns:
        client = turns.pop(0)
        if client not in reads:
            reads[client] = value
        elif value == reads[client]:
            value = reads[client] + 1
        else:
            del reads[client]
            turns += [client, client]
    return value


plans = list(combinations(range(4), 2))
assert len(plans) == 6
assert sum(run(plan) == 1 for plan in plans) == 4
serialized = [(0, 1), (2, 3)]
assert all(run(plan) == 2 for plan in serialized)
assert run((0, 2)) == 1
assert all(repaired(plan) == 2 for plan in plans)
print("Four of six schedules lose an update. The checked write loses none.")
