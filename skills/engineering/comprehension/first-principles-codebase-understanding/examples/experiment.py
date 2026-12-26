import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table ledger(event integer primary key)")
statement = "insert into ledger values (?) on conflict(event) do nothing"


def record(event):
    return db.execute(statement, (event,)).rowcount


try:
    assert record(7) == 1
    db.rollback()
    with db:
        assert record(7) == 1
    with db:
        assert record(7) == 0
        assert record(8) == 1
    rows = db.execute("select event from ledger order by event").fetchall()
    assert rows == [(7,), (8,)]
    print(rows)
finally:
    db.close()
