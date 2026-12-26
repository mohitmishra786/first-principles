from demo import broken, create, probe

assert probe(broken)[:2] == ((False, True), {"tags": ["new", "urgent"], "priority": 1})
expected = {"tags": ["new"], "priority": 1}
assert probe(create) == ((False, False), expected, expected)
assert create({"tags": []}) == {"tags": []}


def add(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items


first = add(1)
assert add(2) == [2] and first == [1]
provided = []
assert add(3, provided) is provided and provided == [3]
shared = dict.fromkeys(["red", "blue"], [])
assert shared["red"] is shared["blue"]
independent = {key: [] for key in shared}
independent["red"].append(1)
assert independent["blue"] == []
