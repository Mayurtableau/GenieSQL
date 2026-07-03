import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "query_history.db")


def _get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _init_db():
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT    UNIQUE NOT NULL,
            email    TEXT,
            password TEXT    NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS query_history (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            username   TEXT NOT NULL,
            question   TEXT NOT NULL,
            query      TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def _hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


# --- Public API ---

def register_user(username: str, email: str, password: str) -> bool:
    """Register a new user. Returns True on success, False if username already exists."""
    _init_db()
    try:
        conn = _get_conn()
        conn.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username.strip(), email.strip(), _hash(password))
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False


def validate_user(username: str, password: str) -> bool:
    """Return True if username/password match a registered user."""
    _init_db()
    conn = _get_conn()
    row = conn.execute(
        "SELECT password FROM users WHERE username = ?", (username.strip(),)
    ).fetchone()
    conn.close()
    return row is not None and row["password"] == _hash(password)


def save_query_history(username: str, question: str, sql_query: str):
    """Persist a NL question + generated SQL for the given user."""
    _init_db()
    conn = _get_conn()
    conn.execute(
        "INSERT INTO query_history (username, question, query) VALUES (?, ?, ?)",
        (username, question, sql_query)
    )
    conn.commit()
    conn.close()


def get_user_history(username: str) -> list:
    """Return list of dicts with keys 'question' and 'query', newest first."""
    _init_db()
    conn = _get_conn()
    rows = conn.execute(
        "SELECT question, query FROM query_history WHERE username = ? ORDER BY created_at DESC",
        (username,)
    ).fetchall()
    conn.close()
    return [{"question": r["question"], "query": r["query"]} for r in rows]
