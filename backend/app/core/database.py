import psycopg
from psycopg.rows import dict_row
from contextlib import contextmanager
from app.core.config import DATABASE_URL

def check_db_connection():
    """Kiểm tra kết nối database khi khởi chạy ứng dụng."""
    try:
        with psycopg.connect(DATABASE_URL) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                print("✅ Kết nối Database thành công!")
    except Exception as e:
        print(f"❌ LỖI: Không thể kết nối đến Database!")
        print(f"Chi tiết: {e}")
        raise RuntimeError(f"Không thể kết nối đến Database. Vui lòng kiểm tra lại cấu hình trong file .env và trạng thái của PostgreSQL.")

@contextmanager
def get_connection():
    """Context manager cho kết nối PostgreSQL."""
    try:
        conn = psycopg.connect(DATABASE_URL, row_factory=dict_row)
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()
    except Exception as e:
        print(f"❌ Lỗi kết nối Database: {e}")
        raise

@contextmanager
def get_cursor():
    """Context manager cho cursor PostgreSQL."""
    with get_connection() as conn:
        cursor = conn.cursor()
        try:
            yield cursor
        finally:
            cursor.close()
