def visit(depth, callback, trace):
    if depth < 0:
        raise ValueError("negative depth")
    trace.append(("enter", depth))
    try:
        if depth:
            visit(depth - 1, callback, trace)
        else:
            callback()
        trace.append(("done", depth))
    finally:
        trace.append(("exit", depth))


def reject():
    raise LookupError("missing section")


events = []
try:
    visit(2, reject, events)
except LookupError:
    pass
assert events == [("enter", 2), ("enter", 1), ("enter", 0),
                  ("exit", 0), ("exit", 1), ("exit", 2)]
print(events)
events.clear()
visit(1, lambda: None, events)
assert events == [("enter", 1), ("enter", 0), ("done", 0), ("exit", 0),
                  ("done", 1), ("exit", 1)]
