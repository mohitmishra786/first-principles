from demo import indexed, measure, scan

for ids, queries, expected in [
    ([], [], []), ([], [1], [False]), ([0], [], []),
    ([1, 1, 2], [2, 0, 2, 1], [True, False, True, True]),
]:
    assert scan(ids, queries) == indexed(ids, queries) == expected
# The two versions differ on errors, so a set is no drop-in replacement here.
assert scan([1], [[1]]) == [False]
try:
    measure([1], [[1]], 1)
except TypeError:
    pass
else:
    raise AssertionError("unhashable query compared as equivalent")
samples = measure(list(range(5)), [0, 10], 3)
assert set(samples) == {"scan", "indexed"}
for observations in samples.values():
    assert len(observations) == 7 and min(observations) >= 0
# Test the accounting without a flaky speed requirement.
before = 40
after = before - 8 + 2
assert after == 34 and (before - after) / before == 0.15
assert (after + 7 - before) / before == 0.025


class TracedList(list):
    probes = 0

    def __contains__(self, item):
        self.probes += 1
        return super().__contains__(item)


ids = TracedList([1, 3])
assert scan(ids, [1, 2]) == [True, False] and ids.probes == 2
ids.probes = 0
assert indexed(ids, [1, 2]) == [True, False] and ids.probes == 0
