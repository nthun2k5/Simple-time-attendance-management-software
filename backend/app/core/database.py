import psycopg
from psycopg.rows import dict_row
from contextlib import contextmanager
from app.core.config import DATABASE_URL

@contextmanager
def get_connection():
    """Context manager cho kết nối PostgreSQL."""
    conn = psycopg.connect(DATABASE_URL, row_factory=dict_row)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

@contextmanager
def get_cursor():
    """Context manager cho cursor PostgreSQL."""
    with get_connection() as conn:
        cursor = conn.cursor()
        try:
            yield cursor
        finally:
            cursor.close()
