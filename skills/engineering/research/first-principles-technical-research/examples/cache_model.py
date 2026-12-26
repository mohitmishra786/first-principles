"""Synthetic serial model. Each time is a mean in milliseconds per request."""
import csv
from pathlib import Path


def estimate(hit_fraction, read_ms, lookup_ms, other_ms, invalidation_ms=0):
    if not 0 <= hit_fraction <= 1 or min(read_ms, lookup_ms, other_ms, invalidation_ms) < 0:
        raise ValueError("invalid probability or time")
    path = lookup_ms + (1 - hit_fraction) * read_ms + invalidation_ms
    return path, other_ms + path


if __name__ == "__main__":
    with Path(__file__).with_name("reads.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            args = {key: float(value) for key, value in row.items()}
            path, total = estimate(**args)
            baseline = args["other_ms"] + args["read_ms"]
            print(f"{args['hit_fraction']:.0%} hit | {path:g} ms read | "
                  f"{total:g} ms total | {1 - total / baseline:.0%} saved")
