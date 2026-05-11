from typing import Optional, List
from app.core.database import get_cursor


def add_log(employee_id: Optional[int], action: str, details: str = "") -> None:
    with get_cursor() as cur:
        cur.execute(
            "INSERT INTO activity_logs (employee_id, action, details) VALUES (%s, %s, %s)",
            (employee_id, action, details)
        )


def get_logs(employee_id: Optional[int] = None, limit: int = 100) -> List[dict]:
    with get_cursor() as cur:
        if employee_id:
            cur.execute(
                "SELECT * FROM activity_logs WHERE employee_id = %s ORDER BY created_at DESC LIMIT %s",
                (employee_id, limit)
            )
        else:
            cur.execute(
                "SELECT * FROM activity_logs ORDER BY created_at DESC LIMIT %s",
                (limit,)
            )
        return cur.fetchall()
