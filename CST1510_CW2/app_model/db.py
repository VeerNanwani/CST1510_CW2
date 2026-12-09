"""
db.py - Week 10: how the rest of the project connects to the database.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"
RAW_CSV_PATH = DB_PATH.with_name("raw.csv")
RECORDS_TABLE = "records"


def connect_database(path=DB_PATH):
    """Open the database and initialize records from raw.csv when needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    table_exists = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (RECORDS_TABLE,),
    ).fetchone()
    if table_exists is None:
        if not RAW_CSV_PATH.is_file():
            conn.close()
            raise FileNotFoundError(
                f"Cannot initialize the {RECORDS_TABLE!r} table: "
                f"data file not found at {RAW_CSV_PATH}."
            )

        from app_model.records import load_csv

        load_csv(conn, RAW_CSV_PATH)

    return conn
