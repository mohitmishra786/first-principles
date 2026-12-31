"""The same 38 minutes of tests, with and without one step that cannot be split."""


def spread(tests, machines):
    load = [0] * machines
    for cost in sorted(tests, reverse=True):
        load[load.index(min(load))] += cost
    return max(load)


def floor(tests, machines):
    """No schedule beats the longest step or a perfectly even split."""
    return max(max(tests), sum(tests) / machines)


OTHER, TARGET = 12, 20
even = [2] * 19
lumpy = [10] + [2] * 14
assert sum(even) == sum(lumpy) == 38
assert OTHER + spread(even, 5) == TARGET
assert OTHER + floor(lumpy, 5) > TARGET
# More machines help the even case. They never beat the longest test.
assert spread(even, 19) == 2
assert spread(lumpy, 1000) == floor(lumpy, 1000) == 10
# Splitting that test restores the original answer.
assert OTHER + spread([5, 5] + [2] * 14, 5) == TARGET
print("Equal totals, opposite answers. The longest test decides.")
