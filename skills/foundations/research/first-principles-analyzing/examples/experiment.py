"""Three ways an average misleads without a single wrong row."""
from fractions import Fraction as F


def overall(groups):
    return F(sum(n * rate for n, rate in groups)) / sum(n for n, _ in groups)


# Users who return within a week. Each row is (users, rate): new, then existing.
before = [(20, F(30, 100)), (80, F(80, 100))]
after = [(80, F(40, 100)), (20, F(90, 100))]
assert all(b[1] > a[1] for a, b in zip(before, after))
assert (overall(before), overall(after)) == (F(70, 100), F(50, 100))
# Hold the mix at its old value and the direction agrees with both groups.
steady = [(old[0], new[1]) for old, new in zip(before, after)]
assert overall(steady) == F(80, 100)

# Average satisfaction rises because unhappy people stopped answering.
scores = [2, 3, 8, 9]
stayed = [s for s in scores if s > 2]
assert F(sum(stayed), len(stayed)) > F(sum(scores), len(scores))


def mean(hours):
    return F(sum(hours), len(hours))


# Quick requests move from email to chat. Nobody works faster or slower.
before = {"email": [1, 1, 10, 12], "chat": [2]}
after = {"email": [10, 12], "chat": [2, 1, 1]}
assert mean(after["email"]) > mean(before["email"])
assert mean(after["chat"]) < mean(before["chat"])
assert mean(sum(after.values(), [])) == mean(sum(before.values(), []))
print("The mix changed, people left, or requests moved between groups.")
