"""Enumerate what a power loss can leave behind while replacing one file.

Model: pending changes may reach the disk in any combination. A sync of a file
covers its contents. A sync of the folder covers names. Real systems vary.
"""
from itertools import combinations

START_NAMES, START_DATA = {"settings": "old"}, {"old": "v1"}

PLANS = {
    "overwrite": [("data", "old", ""), ("data", "old", "v2"), ("sync", "old")],
    "rename without syncing the file": [
        ("data", "new", "v2"), ("name", "settings", "new"), ("sync", "folder")],
    "rename without syncing the folder": [
        ("data", "new", "v2"), ("sync", "new"), ("name", "settings", "new")],
    "sync both": [
        ("data", "new", "v2"), ("sync", "new"), ("name", "settings", "new"),
        ("sync", "folder")],
}


def covers(sync, change):
    return sync[1] == ("folder" if change[0] == "name" else change[1])


def after_power_loss(steps):
    """Every content a reader may find if power fails right after these steps."""
    changes = [(i, s) for i, s in enumerate(steps) if s[0] != "sync"]
    safe = {i for i, change in changes
            if any(s[0] == "sync" and covers(s, change) for s in steps[i + 1:])}
    pending = [i for i, _ in changes if i not in safe]
    found = set()
    for size in range(len(pending) + 1):
        for landed in combinations(pending, size):
            names, data = dict(START_NAMES), dict(START_DATA)
            for i, (kind, target, value) in changes:
                if i in safe or i in landed:
                    (names if kind == "name" else data)[target] = value
            found.add(data.get(names["settings"], ""))
    return found


def during(plan):
    return set().union(*(after_power_loss(plan[:stop]) for stop in range(len(plan) + 1)))


if __name__ == "__main__":
    for name, plan in PLANS.items():
        print(f"{name}: during {sorted(during(plan))}, after {sorted(after_power_loss(plan))}")
