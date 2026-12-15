import os
from contextlib import contextmanager

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def DatabaseConnection():
    # Raises on failure; the Flask error handler turns it into a 500 JSON response
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root"),
        database=os.getenv("DB_NAME", "shopzone"),
    )


@contextmanager
def getCursor(commit=False):
    """Open connection + dict cursor, commit/rollback, always close."""
    conn = DatabaseConnection()
    cursor = conn.cursor(dictionary=True)
    try:
        yield cursor
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()
