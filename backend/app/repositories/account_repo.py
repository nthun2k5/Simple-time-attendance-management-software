from typing import Optional
from app.core.database import get_cursor
from app.core.config import DEFAULT_PASSWORD
import bcrypt


def _hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())


def get_account_by_username(username: str) -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute(
            """SELECT a.*, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban AS phong_ban
               FROM accounts a
               JOIN employees e ON a.employee_id = e.id
               LEFT JOIN departments d ON d.id = e.department_id
               WHERE a.username = %s AND a.is_active = TRUE""",
            (username,)
        )
        return cur.fetchone()


def get_account_by_employee_id(employee_id: int) -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute(
            "SELECT * FROM accounts WHERE employee_id = %s AND is_active = TRUE",
            (employee_id,)
        )
        return cur.fetchone()


def reset_password(employee_id: int, new_password: Optional[str] = None) -> bool:
    pwd = new_password if new_password else DEFAULT_PASSWORD
    hashed = _hash_password(pwd)
    with get_cursor() as cur:
        cur.execute(
            "UPDATE accounts SET password_hash = %s WHERE employee_id = %s RETURNING id",
            (hashed, employee_id)
        )
        return cur.fetchone() is not None
