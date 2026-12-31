"""Bound what a change can achieve before designing it. Times are in minutes."""


def left_over(stages, changed):
    """Time that remains even if every changed stage becomes free."""
    unknown = set(changed) - set(stages)
    if unknown:
        raise ValueError(f"unknown stage: {sorted(unknown)}")
    return sum(cost for name, cost in stages.items() if name not in changed)


def spread(tests, machines):
    """Finish time of one feasible schedule. A better schedule may exist."""
    if machines < 1:
        raise ValueError("need a machine")
    load = [0] * machines
    for cost in sorted(tests, reverse=True):
        load[load.index(min(load))] += cost
    return max(load)


PIPELINE = {"build": 6, "test": 38, "roll out": 6}

if __name__ == "__main__":
    print("free build and roll out:", left_over(PIPELINE, {"build", "roll out"}))
    print("free tests:", left_over(PIPELINE, {"test"}))
    print("tests on five machines:", spread([2] * 19, 5))
