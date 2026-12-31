"""Listeners cannot turn back, so a claim must follow what it rests on."""
from itertools import permutations

RESTS_ON = {
    "drafts are lost": [],
    "one-day test missed it": [],
    "fix needs a week": ["one-day test missed it"],
    "release later": ["drafts are lost", "fix needs a week"],
}


def first_leap(order, opening=()):
    """First claim made before its support, unless announced as the opening request."""
    heard = set()
    for claim in order:
        if claim not in opening and not set(RESTS_ON[claim]) <= heard:
            return claim
        heard.add(claim)
    return None


followable = [o for o in permutations(RESTS_ON) if first_leap(o) is None]
assert followable and all(o[-1] == "release later" for o in followable)
assert first_leap(("drafts are lost", "fix needs a week", "one-day test missed it",
                   "release later")) == "fix needs a week"
# A stated request may come first. Its reasons still need their own order.
ask = ("release later",)
good = ask + ("drafts are lost", "one-day test missed it", "fix needs a week")
bad = ask + ("fix needs a week", "one-day test missed it", "drafts are lost")
assert first_leap(good, opening=ask) is None
assert first_leap(bad, opening=ask) == "fix needs a week"
print("Open with the request, then give each reason after what it rests on.")
