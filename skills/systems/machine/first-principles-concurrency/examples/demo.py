"""Try every order of a few steps. Each step is indivisible in this model."""


def endings(programs, shared):
    """Return every final state. A step returns False while it has to wait."""
    found = set()

    def walk(at, shared, private):
        waiting = [who for who, steps in enumerate(programs) if at[who] < len(steps)]
        moved = False
        for who in waiting:
            state, own = dict(shared), [dict(p) for p in private]
            if programs[who][at[who]](state, own[who]) is False:
                continue
            moved = True
            walk(at[:who] + (at[who] + 1,) + at[who + 1:], state, own)
        if not moved:
            found.add(("stuck" if waiting else "finished", tuple(sorted(shared.items()))))

    walk((0,) * len(programs), shared, [{} for _ in programs])
    return found


def check(state, own):
    own["enough"] = state["balance"] >= 80


def subtract(state, own):
    if own["enough"]:
        state["balance"] -= 80


def check_and_subtract(state, own):
    check(state, own)
    subtract(state, own)


def balances(program, start):
    return sorted(dict(state)["balance"]
                  for _, state in endings([program, program], {"balance": start}))


if __name__ == "__main__":
    print("two steps, start 100:", balances([check, subtract], 100))
    print("one step, start 100:", balances([check_and_subtract], 100))
    print("two steps, start 200:", balances([check, subtract], 200))
