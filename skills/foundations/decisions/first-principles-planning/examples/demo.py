"""Earliest finish when only real dependencies force an order."""


def finish(steps):
    """Map each step to its earliest finish. Assumes enough people for parallel work."""
    done = {}

    def visit(name, path=()):
        if name in path:
            raise ValueError("steps wait for each other: " + " → ".join([*path, name]))
        if name not in done:
            days, needs = steps[name]
            done[name] = days + max((visit(n, (*path, name)) for n in needs), default=0)
        return done[name]

    for name in steps:
        visit(name)
    return done


MOVE = {
    "export sample": (1, []),
    "check old dates": (1, ["export sample"]),
    "build import": (8, ["check old dates"]),
    "write help": (4, []),
    "switch over": (1, ["build import", "write help"]),
}

if __name__ == "__main__":
    print("finish:", finish(MOVE)["switch over"])
    print("finish with longer help pages:",
          finish(MOVE | {"write help": (12, [])})["switch over"])
