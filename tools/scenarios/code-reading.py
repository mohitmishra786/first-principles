from demo import alarm

seen = []
stream = iter([None, 0, 5, 9])
assert alarm(stream, 5, seen) == 2 and seen == [0, 5]
assert next(stream) == 9
assert alarm([], 0, []) is None
assert alarm([0], 0, []) == 0
assert alarm([None, 1], 2, []) is None
seen.clear()
assert not all(seen.append(x) or x for x in [1, 0, 2])
assert seen == [1, 0] and all([])


def cleanup(items, mutate):
    try:
        return items
    finally:
        if mutate:
            items.append(3)
        else:
            items = [3]


original = [1]
assert cleanup(original, False) is original and original == [1]
assert cleanup(original, True) is original and original == [1, 3]
