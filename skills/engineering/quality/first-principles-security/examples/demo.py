"""Two paths to someone else's data, each beside the version that closes it.

Invented records in a temporary database. The unsafe versions exist to be compared.
"""
import sqlite3


def shop():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE invoices (id INTEGER PRIMARY KEY, owner TEXT, name TEXT, amount INTEGER);
        INSERT INTO invoices VALUES (1, 'ana', 'Ana', 30), (2, 'ben', 'O''Brien', 70);
    """)
    return db


def open_signed_in(db, user, number):
    """Unsafe. Asks who you are and never whether this invoice is yours."""
    if user is None:
        raise PermissionError("sign in")
    return db.execute("SELECT amount FROM invoices WHERE id = ?", (number,)).fetchone()


def open_owned(db, user, number):
    if user is None:
        raise PermissionError("sign in")
    return db.execute("SELECT amount FROM invoices WHERE id = ? AND owner = ?",
                      (number, user)).fetchone()


def search_joined(db, name):
    """Unsafe. The visitor's text becomes part of the command."""
    return db.execute(f"SELECT id FROM invoices WHERE name = '{name}'").fetchall()


def search_separate(db, name):
    return db.execute("SELECT id FROM invoices WHERE name = ?", (name,)).fetchall()


if __name__ == "__main__":
    db = shop()
    print("ana opens invoice 2, sign-in check only:", open_signed_in(db, "ana", 2))
    print("ana opens invoice 2, ownership check:", open_owned(db, "ana", 2))
    text = "x' OR 'a' = 'a"
    print("joined search returns:", len(search_joined(db, text)), "records")
    print("separate search returns:", len(search_separate(db, text)), "records")
    db.close()
