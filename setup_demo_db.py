"""
Run this once to create the demo SQLite database with sample data.
    python setup_demo_db.py
"""
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "demo.db")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# --- customers ---
cur.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id   INTEGER PRIMARY KEY,
    name          TEXT    NOT NULL,
    email         TEXT,
    region        TEXT,
    signup_date   TEXT
)
""")

# --- products ---
cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id    INTEGER PRIMARY KEY,
    product_name  TEXT    NOT NULL,
    category      TEXT,
    price         REAL
)
""")

# --- orders ---
cur.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id      INTEGER PRIMARY KEY,
    customer_id   INTEGER,
    product_id    INTEGER,
    quantity      INTEGER,
    order_date    TEXT,
    total_amount  REAL
)
""")

# --- seed customers ---
cur.executemany(
    "INSERT OR IGNORE INTO customers VALUES (?,?,?,?,?)",
    [
        (1,  "Alice Johnson",   "alice@example.com",   "North", "2023-01-15"),
        (2,  "Bob Smith",       "bob@example.com",     "South", "2023-02-20"),
        (3,  "Carol White",     "carol@example.com",   "East",  "2023-03-10"),
        (4,  "David Brown",     "david@example.com",   "West",  "2023-04-05"),
        (5,  "Eva Martinez",    "eva@example.com",     "North", "2023-05-18"),
        (6,  "Frank Lee",       "frank@example.com",   "South", "2023-06-22"),
        (7,  "Grace Kim",       "grace@example.com",   "East",  "2023-07-30"),
        (8,  "Henry Wilson",    "henry@example.com",   "West",  "2023-08-14"),
        (9,  "Isla Davis",      "isla@example.com",    "North", "2023-09-09"),
        (10, "Jack Taylor",     "jack@example.com",    "South", "2023-10-01"),
    ]
)

# --- seed products ---
cur.executemany(
    "INSERT OR IGNORE INTO products VALUES (?,?,?,?)",
    [
        (1, "Laptop Pro",      "Electronics", 1299.99),
        (2, "Wireless Mouse",  "Electronics",   29.99),
        (3, "Standing Desk",   "Furniture",    499.99),
        (4, "Office Chair",    "Furniture",    349.99),
        (5, "Notebook Pack",   "Stationery",    12.99),
        (6, "HDMI Cable",      "Electronics",   14.99),
        (7, "Monitor 27inch",  "Electronics",  399.99),
        (8, "Keyboard",        "Electronics",   79.99),
        (9, "Webcam HD",       "Electronics",   89.99),
        (10,"USB Hub",         "Electronics",   34.99),
    ]
)

# --- seed orders ---
cur.executemany(
    "INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?,?)",
    [
        (1,  1, 1, 1, "2024-01-10", 1299.99),
        (2,  2, 2, 3, "2024-01-15",   89.97),
        (3,  3, 3, 1, "2024-02-01",  499.99),
        (4,  4, 4, 2, "2024-02-14",  699.98),
        (5,  5, 5, 5, "2024-03-05",   64.95),
        (6,  1, 7, 1, "2024-03-20",  399.99),
        (7,  6, 8, 1, "2024-04-02",   79.99),
        (8,  7, 9, 2, "2024-04-18",  179.98),
        (9,  8, 10,3, "2024-05-06",  104.97),
        (10, 9, 1, 1, "2024-05-22", 1299.99),
        (11, 10,2, 2, "2024-06-01",   59.98),
        (12, 2, 7, 1, "2024-06-15",  399.99),
        (13, 3, 8, 1, "2024-07-04",   79.99),
        (14, 4, 9, 1, "2024-07-19",   89.99),
        (15, 5, 3, 1, "2024-08-08",  499.99),
        (16, 6, 1, 1, "2024-08-25", 1299.99),
        (17, 7, 6, 4, "2024-09-03",   59.96),
        (18, 8, 4, 1, "2024-09-17",  349.99),
        (19, 9, 5, 3, "2024-10-10",   38.97),
        (20, 10,1, 1, "2024-10-28", 1299.99),
    ]
)

conn.commit()
conn.close()
print(f"[OK] Demo database created at: {DB_PATH}")
print("   Tables: customers, products, orders")
print("   Rows  : 10 customers, 10 products, 20 orders")
