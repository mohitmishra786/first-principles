"""Two ways to ask for the next page while new items keep arriving."""


def by_position(items, skip, size):
    return items[skip:skip + size]


def after_item(items, last, size):
    """Items are newest first. Continue below the last one the caller saw."""
    return [i for i in items if last is None or i < last][:size]


def read_all(items, use_position, arrive=None, leave=None):
    items, seen, size = list(items), [], 2
    while True:
        page = (by_position(items, len(seen), size) if use_position
                else after_item(items, seen[-1] if seen else None, size))
        if not page:
            return seen
        seen += page
        # One change lands between the first and second page.
        if arrive is not None:
            items, arrive = [arrive, *items], None
        if leave is not None:
            items, leave = [i for i in items if i != leave], None


start = [6, 5, 4, 3, 2, 1]
# On a quiet list both designs look equally correct.
assert read_all(start, True) == read_all(start, False) == start
assert read_all(start, True, arrive=7) == [6, 5, 5, 4, 3, 2, 1]
assert read_all(start, True, leave=6) == [6, 5, 3, 2, 1]
assert read_all(start, False, arrive=7) == start
assert read_all(start, False, leave=6) == start
print("Positions repeat or skip items. A marker taken from the data does not.")
