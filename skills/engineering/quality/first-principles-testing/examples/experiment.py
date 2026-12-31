"""An expected answer must come from somewhere other than the code under test."""
from itertools import combinations_with_replacement


def merge(spans):
    """Join whole-day bookings that overlap or touch, such as 1-2 and 3-4."""
    out = []
    for start, end in sorted(spans):
        if out and start <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], end))
        else:
            out.append((start, end))
    return out


def merge_wrong(spans):
    """Forgets that a later booking can end before the current one does."""
    out = []
    for start, end in sorted(spans):
        if out and start <= out[-1][1] + 1:
            out[-1] = (out[-1][0], end)
        else:
            out.append((start, end))
    return out


def days(spans):
    """Slow and obvious. List every booked day."""
    return {day for start, end in spans for day in range(start, end + 1)}


def correct(program, spans):
    result = program(spans)
    apart = all(a[1] + 1 < b[0] for a, b in zip(result, result[1:]))
    return days(result) == days(spans) and apart


example = [(1, 2), (2, 4), (7, 8)]
assert merge(example) == merge_wrong(example) == [(1, 4), (7, 8)]
# Comparing the program with a copy of itself accepts any mistake.
copied = merge_wrong
nested = [(1, 5), (2, 3)]
assert merge_wrong(nested) == copied(nested) and not correct(merge_wrong, nested)

every_span = [(a, b) for a in range(5) for b in range(a, 5)]
cases = [list(c) for n in range(4) for c in combinations_with_replacement(every_span, n)]
assert all(correct(merge, case) for case in cases)
assert any(not correct(merge_wrong, case) for case in cases)
print("The slow version rejects the mistake that the example and the copy accept.")
