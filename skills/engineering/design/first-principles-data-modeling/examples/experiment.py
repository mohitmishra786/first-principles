"""One missing fact rewrites old receipts. One extra copy goes stale."""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL);
CREATE TABLE lines (product INTEGER NOT NULL REFERENCES products, quantity INTEGER NOT NULL,
                    price_paid INTEGER NOT NULL, product_name TEXT NOT NULL);
INSERT INTO products VALUES (1, 'tea', 4);
INSERT INTO lines VALUES (1, 3, 4, 'tea');
""")
FROM_TODAY = "SELECT sum(quantity * price) FROM lines JOIN products ON id = product"
FROM_SALE = "SELECT sum(quantity * price_paid) FROM lines"


def ask(query):
    return db.execute(query).fetchone()[0]


# Both queries agree on the day of the sale, so an early test cannot tell them apart.
assert ask(FROM_TODAY) == ask(FROM_SALE) == 12
db.execute("UPDATE products SET price = 5")
assert ask(FROM_TODAY) == 15 and ask(FROM_SALE) == 12

# The copied name is a different case. Fixing a typo should reach every reader.
db.execute("UPDATE products SET name = 'green tea'")
assert ask("SELECT product_name FROM lines") == "tea"
assert ask("SELECT name FROM lines JOIN products ON id = product") == "green tea"
db.close()
print("Price paid is its own fact. The copied name is a second home for one fact.")
