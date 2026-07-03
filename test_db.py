import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "demo.db")

def get_table_schema():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Get all user-created tables
    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name NOT LIKE 'sqlite_%'
    """)
    tables = [row[0] for row in cursor.fetchall()]

    schema = {}
    for table_name in tables:
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = [row[1] for row in cursor.fetchall()]
        schema[table_name] = columns

    conn.close()
    return schema
