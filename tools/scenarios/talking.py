from demo import DIFFERENT, SAME, better_trades, split_everything

assert split_everything(DIFFERENT) == split_everything(SAME) == (5, 5)
# Ben takes "no cooking" and Ana takes "no cleaning".
assert better_trades(DIFFERENT) == {(1, 0): (8, 8)}
assert better_trades(SAME) == {}
# One issue cannot be traded, however strongly people feel.
assert better_trades({"price": (9, 9)}) == {}
# A bigger total is no trade if one person ends up worse off than the split.
assert better_trades({"a": (1, 10), "b": (4, 5)}) == {(1, 0): (4, 10)}
# Transfer to a job offer with three issues.
offer = {"start date": (1, 6), "remote days": (7, 2), "title": (2, 2)}
assert (1, 0, 0) in better_trades(offer)
