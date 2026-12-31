from demo import MOVE, finish

assert finish(MOVE)["switch over"] == 11
assert finish(MOVE | {"write help": (12, [])})["switch over"] == 13
# Finishing help sooner leaves the date alone. Shortening the import moves it.
assert finish(MOVE | {"write help": (1, [])})["switch over"] == 11
assert finish(MOVE | {"build import": (5, ["check old dates"])})["switch over"] == 8
# Testing late gives the same finish but learns on day ten instead of day two.
late = {"export sample": (1, []), "build import": (8, ["export sample"]),
        "check old dates": (1, ["build import"]), "write help": (4, []),
        "switch over": (1, ["check old dates", "write help"])}
assert finish(late)["switch over"] == 11
assert finish(late)["check old dates"] == 10 and finish(MOVE)["check old dates"] == 2
assert finish({}) == {}
try:
    finish({"a": (1, ["b"]), "b": (1, ["a"])})
except ValueError:
    pass
else:
    raise AssertionError("accepted a circular plan")
