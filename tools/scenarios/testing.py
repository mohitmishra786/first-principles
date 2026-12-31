from demo import BETTER, FIRST, MISTAKES, delivery, passes, survivors

assert survivors(FIRST) == ["limit excluded", "wrong limit"]
assert survivors(BETTER) == []
assert survivors({}) == list(MISTAKES)
# One more ordinary value adds nothing. Each limit value removes one mistake.
assert survivors(FIRST | {81: 0}) == survivors(FIRST)
assert survivors(FIRST | {50: 0}) == ["wrong limit"]
assert survivors(FIRST | {49: 5}) == ["limit excluded"]
# A suite that contradicts the intended program is rejected.
try:
    survivors({50: 5})
except ValueError:
    pass
else:
    raise AssertionError("accepted a wrong expectation")
# Known limit: nobody imagined this mistake, so the better suite misses it.
assert passes(lambda total: -1 if total > 1000 else delivery(total), BETTER)
