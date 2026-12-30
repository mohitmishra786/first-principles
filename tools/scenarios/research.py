from demo import Record, archive, evidence

assert evidence(archive[:2], "entries") == {120: {"A"}}
assert evidence(archive[::-1], "entries") == {118: {"C"}}
assert evidence(archive, "visitors") == {}
assert evidence(archive, "members") == {90: {"D"}}
surveys = [Record("X", "heated", 61, "X"), Record("Y", "heated", 67, "Y")]
assert evidence(surveys, "heated") == {61: {"X"}, 67: {"Y"}}
assert evidence([], "heated") == {}
# A correction can move a figure to another unit. The old reading must go too.
moved = [Record("A", "entries", 120, "A"), Record("C", "members", 120, "C", "A")]
assert evidence(moved, "entries") == {}
assert evidence(moved, "members") == {120: {"C"}}
