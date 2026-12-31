from demo import balances, check, check_and_subtract, endings, subtract

assert balances([check, subtract], 100) == [-60, 20]
assert balances([check_and_subtract], 100) == [20]
# Enough money hides the hole completely.
assert balances([check, subtract], 200) == [40]
# Two reads then two writes also lose an update, a different failure.


def read(state, own):
    own["seen"] = state["count"]


def store(state, own):
    state["count"] = own["seen"] + 1


counts = {dict(s)["count"] for _, s in endings([[read, store]] * 2, {"count": 0})}
assert counts == {1, 2}
assert {dict(s)["count"] for _, s in endings([[read, store]], {"count": 0})} == {1}
# A step that can never run is reported, not skipped.
assert {end for end, _ in endings([[lambda s, o: False]], {"count": 0})} == {"stuck"}
assert endings([], {"count": 0}) == {("finished", (("count", 0),))}
