from math import ceil
from statistics import mean


def p95(samples):
    return sorted(samples)[ceil(0.95 * len(samples)) - 1]


steady = [10] * 100
burst = [9] * 90 + [19] * 10
assert mean(steady) == mean(burst) == 10
assert (p95(steady), p95(burst)) == (10, 19)
assert p95([1] * 95 + [99] * 5) == 1
assert p95([1] * 94 + [99] * 6) == 99
print("Equal 10 ms means. Nearest-rank p95 is 10 vs 19 ms.")
