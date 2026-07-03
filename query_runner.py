import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "demo.db")

def run_query(query):
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        if rows:
            columns = list(rows[0].keys())
            return columns, [list(row) for row in rows]
        else:
            return [], []
    except Exception as e:
        return [], str(e)
    finally:
        conn.close()
