"""Let the store refuse an order that contradicts itself."""
import sqlite3

LOOSE = "status <> 'shipped' OR shipped_at >= paid_at"
STRICT = """
    (status IN ('placed', 'cancelled') AND paid_at IS NULL AND shipped_at IS NULL)
    OR (status = 'paid' AND paid_at IS NOT NULL AND shipped_at IS NULL)
    OR (status = 'shipped' AND paid_at IS NOT NULL AND shipped_at IS NOT NULL
        AND shipped_at >= paid_at)
"""


def accepts(rule, status, paid_at=None, shipped_at=None):
    """Try one row in a fresh database. The rule comes from this file only."""
    db = sqlite3.connect(":memory:")
    try:
        db.execute(f"CREATE TABLE orders (status TEXT NOT NULL, paid_at INTEGER, "
                   f"shipped_at INTEGER, CHECK ({rule}))")
        db.execute("INSERT INTO orders VALUES (?, ?, ?)", (status, paid_at, shipped_at))
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        db.close()


if __name__ == "__main__":
    print("shipped on day 3, paid on day 1:", accepts(STRICT, "shipped", 1, 3))
    print("shipped, never paid, loose rule:", accepts(LOOSE, "shipped", None, 3))
    print("shipped, never paid, strict rule:", accepts(STRICT, "shipped", None, 3))
