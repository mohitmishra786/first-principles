from demo import by_column, by_row, loads

assert loads(by_row(8, 8), 4, 4) == 16 and loads(by_column(8, 8), 4, 4) == 64
assert loads(by_column(8, 8), 4, 8) == 16
assert sorted(by_row(3, 5)) == sorted(by_column(3, 5)) == list(range(15))
# Rereading resident data loads nothing more. A larger loop evicts itself.
assert loads([0, 1, 2, 3] * 5, 1, 4) == 4
assert loads([0, 1, 2, 3, 4] * 5, 1, 4) == 25
assert loads([], 4, 4) == 0
# Transfer to a tall table with one column. Both orders are the same walk.
assert by_row(9, 1) == by_column(9, 1)
try:
    loads([1], 0, 4)
except ValueError:
    pass
else:
    raise AssertionError("accepted an empty block")
