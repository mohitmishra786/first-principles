"""Tiny exact search with a common window and no setup time."""
from itertools import product


def assign(count, duration, rooms, window):
    if min(count, rooms, window) < 0 or duration <= 0:
        raise ValueError("invalid workload")
    for plan in product(range(rooms), repeat=count):
        if all(plan.count(room) * duration <= window for room in range(rooms)):
            return plan
    return None


if __name__ == "__main__":
    for hours in (4, 3):
        print(hours, assign(3, 2, 2, hours))
