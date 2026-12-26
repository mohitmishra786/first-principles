"""One fresh index per call. Report milliseconds per batch."""
from statistics import median
from time import perf_counter_ns


def scan(ids, queries):
    return [q in ids for q in queries]


def indexed(ids, queries):
    index = set(ids)
    return [q in index for q in queries]


def measure(ids, queries, repeats, rounds=7):
    if scan(ids, queries) != indexed(ids, queries):
        raise ValueError("results disagree")
    samples = {"scan": [], "indexed": []}
    for i in range(rounds):
        order = (scan, indexed) if i % 2 == 0 else (indexed, scan)
        for fn in order:
            start = perf_counter_ns()
            for _ in range(repeats):
                fn(ids, queries)
            elapsed = perf_counter_ns() - start
            samples[fn.__name__].append(elapsed / repeats / 1_000_000)
    return samples


if __name__ == "__main__":
    ids = list(range(5000))
    for label, queries, repeats in [("misses", [-1] * 400, 1), ("first", [0], 100)]:
        for name, times in measure(ids, queries, repeats).items():
            print(label, name, "median ms", round(median(times), 6),
                  "range", min(times), max(times))
