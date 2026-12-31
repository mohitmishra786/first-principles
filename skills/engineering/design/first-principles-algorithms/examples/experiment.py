"""One pass and one counter can find a majority, if a majority exists."""
from itertools import product


def candidate(votes):
    """Cancel pairs of different votes. A true majority cannot be fully cancelled."""
    leader, lead = None, 0
    for vote in votes:
        if lead == 0:
            leader = vote
        lead += 1 if vote == leader else -1
    return leader


def majority(votes):
    """The second pass checks the assumption the first pass relied on."""
    leader = candidate(votes)
    return leader if votes and votes.count(leader) * 2 > len(votes) else None


def obvious(votes):
    return next((v for v in set(votes) if votes.count(v) * 2 > len(votes)), None)


cases = [list(c) for n in range(7) for c in product("ABC", repeat=n)]
assert all(majority(votes) == obvious(votes) for votes in cases)
# With a majority the first pass is enough. Without one it still names somebody.
assert all(candidate(v) == obvious(v) for v in cases if obvious(v))
assert candidate(list("AABBC")) == "C" and obvious(list("AABBC")) is None
print("The single pass answers a narrower question than it appears to.")
