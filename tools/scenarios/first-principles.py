from demo import PIPELINE, left_over, spread

assert left_over(PIPELINE, {"build", "roll out"}) == 38
assert left_over(PIPELINE, {"test"}) == 12
assert left_over(PIPELINE, set()) == 50
assert left_over(PIPELINE, set(PIPELINE)) == 0
assert spread([2] * 19, 5) == 8
assert spread([], 3) == 0
# Transfer: a report where approval waits dominate the writing.
report = {"write": 2, "wait for approval": 9, "send": 1}
assert left_over(report, {"write", "send"}) == 9
for bad in (lambda: left_over(PIPELINE, {"deploy"}), lambda: spread([1], 0)):
    try:
        bad()
    except ValueError:
        continue
    raise AssertionError("invalid input accepted")
