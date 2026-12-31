"""Two failures that survive a reasonable first repair."""
from demo import endings


def finished(programs, shared):
    return {tuple(state) for end, state in endings(programs, shared) if end == "finished"}


# Rule: at least one doctor stays on call. Each reads both rows and writes only their own.
def look(state, own):
    own["others"] = state["ana"] + state["ben"] - 1


def leave(name):
    def step(state, own):
        if own["others"] >= 1:
            state[name] = 0
    return step


def look_and_leave(name):
    def step(state, own):
        look(state, own)
        leave(name)(state, own)
    return step


both_on = {"ana": 1, "ben": 1}
nobody = (("ana", 0), ("ben", 0))
# No row has two writers, so a check for conflicting writes sees nothing wrong.
assert nobody in finished([[look, leave("ana")], [look, leave("ben")]], both_on)
assert nobody not in finished([[look_and_leave("ana")], [look_and_leave("ben")]], both_on)


def take(lock):
    def step(state, own):
        if state[lock]:
            return False
        state[lock] = 1
    return step


def release(state, own):
    state.update(a=0, b=0)


free = {"a": 0, "b": 0}
opposite = endings([[take("a"), take("b"), release], [take("b"), take("a"), release]], free)
same = endings([[take("a"), take("b"), release], [take("a"), take("b"), release]], free)
# Opposite orders usually finish too, which is why the bug hides.
assert {end for end, _ in opposite} == {"finished", "stuck"}
assert {end for end, _ in same} == {"finished"}
print("The rule spans two rows, and the locks need one shared order.")
