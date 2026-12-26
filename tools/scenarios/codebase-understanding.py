from collections import deque
from demo import trace, dispatch

assert trace(False) == (202, set(), {42}, [])
assert trace(True) == (202, set(), set(), [42])
events = deque([("unbound", 91)])
try:
    dispatch(events, {})
except KeyError as exc:
    assert exc.args == ("unbound",) and not events
else:
    raise AssertionError("missing handler silently ignored")

# Transfer across a synchronous boundary with a bypass and a failed load.
cache, requests, reads = {}, [], []


def fetch(key):
    requests.append(key)
    if key not in cache:
        reads.append(key)
        cache[key] = {"a": 1}[key]
    return cache[key]


assert fetch("a") == fetch("a") == 1
try:
    fetch("b")
except KeyError:
    pass
assert requests == ["a", "a", "b"] and reads == ["a", "b"]
assert cache == {"a": 1}
