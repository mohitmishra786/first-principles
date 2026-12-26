from collections import deque

from api import submit
from worker import dispatch


def trace(preview):
    events, rows, audit = deque(), set(), []
    handlers = {"order": audit.append if preview else rows.add}
    status = submit(events, 42)
    before = rows.copy()
    dispatch(events, handlers)
    return status, before, rows, audit


if __name__ == "__main__":
    for mode in (False, True):
        print(mode, trace(mode))
