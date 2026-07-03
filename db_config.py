import os

DB_PATH = os.path.join(os.path.dirname(__file__), "demo.db")

DB_CONFIG = {
    "db_type": "sqlite",
    "path": DB_PATH
}
