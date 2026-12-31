"""Votes that overlap, leaders that return, unfinished work and retries."""
from itertools import combinations


def always_overlap(machines, readers, writers):
    group = range(machines)
    return all(set(r) & set(w) for r in combinations(group, readers)
               for w in combinations(group, writers))


# A read meets the latest confirmed write only if the two groups must share a machine.
for n in range(1, 6):
    for r in range(1, n + 1):
        for w in range(1, n + 1):
            assert always_overlap(n, r, w) == (r + w > n)


class Store:
    def __init__(self, checks_turn):
        self.value, self.turn, self.checks_turn = None, 0, checks_turn

    def write(self, value, turn):
        if self.checks_turn and turn < self.turn:
            return False
        self.value, self.turn = value, turn
        return True


def old_leader_returns(store):
    """Leader 1 pauses, leader 2 takes over, then leader 1 wakes and writes."""
    store.write("from leader 2", turn=2)
    store.write("from leader 1", turn=1)
    return store.value


assert old_leader_returns(Store(checks_turn=False)) == "from leader 1"
assert old_leader_returns(Store(checks_turn=True)) == "from leader 2"


def emails(sent_before_stopping, resend):
    """A worker records "started" and stops. The next one sees only that record."""
    return int(sent_before_stopping) + int(resend)


# Neither rule sends exactly one email in both histories.
assert [emails(sent, resend=True) for sent in (False, True)] == [1, 2]
assert [emails(sent, resend=False) for sent in (False, True)] == [0, 1]


def calls_reaching_the_bottom(layers, tries):
    """Everything below is down and each layer tries again by itself."""
    if layers == 0:
        return 1
    return sum(calls_reaching_the_bottom(layers - 1, tries) for _ in range(tries))


assert calls_reaching_the_bottom(layers=1, tries=3) == 3
assert calls_reaching_the_bottom(layers=3, tries=3) == 27
print("Groups must overlap, resources must check, and one layer should retry.")
