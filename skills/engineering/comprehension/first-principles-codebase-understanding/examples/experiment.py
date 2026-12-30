import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table ledger(event integer primary key)")
statement = "insert into ledger values (?) on conflict(event) do nothing"


def record(event):
    return db.execute(statement, (event,)).rowcount


def notices(event, outbox):
    """Deliver twice. The worker dies after its first commit, before sending."""
    sent = []
    for crashed in (True, False):
        with db:
            new = record(event)
            if new and outbox:
                db.execute("insert into outbox values (?)", (event,))
        if crashed:
            continue
        if outbox:
            sent += [row[0] for row in db.execute("select event from outbox")]
        elif new:
            sent.append(event)
    return sent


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
    db.execute("create table outbox(event integer primary key)")
    assert notices(9, outbox=False) == []
    assert notices(10, outbox=True) == [10]
    print("Sending only on a new row lost notice 9. The outbox kept 10.")
finally:
    db.close()
