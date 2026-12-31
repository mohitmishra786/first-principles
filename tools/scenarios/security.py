import sqlite3

from demo import open_owned, open_signed_in, search_joined, search_separate, shop

db = shop()
# The owner sees the same thing either way, so a friendly test finds no difference.
assert open_signed_in(db, "ana", 1) == open_owned(db, "ana", 1) == (30,)
assert open_signed_in(db, "ana", 2) == (70,) and open_owned(db, "ana", 2) is None
# Forbidden and missing look the same from outside.
assert open_owned(db, "ana", 2) == open_owned(db, "ana", 99)
for opener in (open_signed_in, open_owned):
    try:
        opener(db, None, 1)
    except PermissionError:
        continue
    raise AssertionError("opened without signing in")
assert search_joined(db, "Ana") == search_separate(db, "Ana") == [(1,)]
# A real name breaks the joined query and works in the separate one.
try:
    search_joined(db, "O'Brien")
except sqlite3.OperationalError:
    pass
else:
    raise AssertionError("expected the joined query to break")
assert search_separate(db, "O'Brien") == [(2,)]
assert len(search_joined(db, "x' OR 'a' = 'a")) == 2
assert search_separate(db, "x' OR 'a' = 'a") == []
db.close()
