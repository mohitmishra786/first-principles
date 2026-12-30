from demo import recovery

assert recovery(300, 6, 8) == 150
assert recovery(300, 6, 16) == 30
assert recovery(300, 6, 9) > 75
assert recovery(300, 6, 10) == 75
assert recovery(0, 6, 6) == 0
assert recovery(600, 40, 40) is None
# An empty queue does not make an overloaded pool recovered.
assert recovery(0, 40, 20) is None
assert recovery(600, 30, (2 - 1) * 20) is None
assert recovery(600, 30, (3 - 1) * 20) == 60
assert recovery(8 * 90, 8, 12) == 180
try:
    recovery(-1, 2, 3)
except ValueError:
    pass
else:
    raise AssertionError("negative backlog")
