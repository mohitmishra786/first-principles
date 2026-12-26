from demo import assign

assert assign(3, 2, 2, 4) == (0, 0, 1)
assert assign(3, 2, 2, 3) is None
assert assign(3, 2, 3, 3) == (0, 1, 2)
assert assign(0, 1, 0, 0) == ()
assert assign(4, 1, 2, 2) is not None
assert assign(4, 1, 2, 1) is None
# Transfer with migration allowed. Count work and check each simultaneous slot.
lanes = ("AAB", "BCC")
assert all("".join(lanes).count(j) == 2 for j in "ABC")
assert all(x != y for x, y in zip(*lanes))
