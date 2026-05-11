from typing import List, Optional
from datetime import date
from app.core.database import get_cursor

def create_leave_request(employee_id: int, start_date: date, end_date: date, reason: str) -> dict:
    with get_cursor() as cur:
        cur.execute(
            """INSERT INTO leave_requests (employee_id, start_date, end_date, reason)
               VALUES (%s, %s, %s, %s) RETURNING *""",
            (employee_id, start_date, end_date, reason)
        )
        return cur.fetchone()

def get_employee_leave_requests(employee_id: int) -> List[dict]:
    with get_cursor() as cur:
        cur.execute(
            """SELECT lr.*, e.ten_nhan_vien, e.ma_nhan_vien 
               FROM leave_requests lr
               JOIN employees e ON lr.employee_id = e.id
               WHERE lr.employee_id = %s
               ORDER BY lr.created_at DESC""",
            (employee_id,)
        )
        return cur.fetchall()

def get_all_leave_requests(status: Optional[str] = None) -> List[dict]:
    sql = """SELECT lr.*, e.ten_nhan_vien, e.ma_nhan_vien 
             FROM leave_requests lr
             JOIN employees e ON lr.employee_id = e.id
             WHERE 1=1"""
    params = []
    if status:
        sql += " AND lr.status = %s"
        params.append(status)
    sql += " ORDER BY CASE WHEN lr.status = 'pending' THEN 0 ELSE 1 END, lr.created_at DESC"
    
    with get_cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()

def update_leave_status(request_id: int, status: str, approver_id: int, comment: str = "") -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute(
            """UPDATE leave_requests 
               SET status = %s, approver_id = %s, comment = %s, updated_at = CURRENT_TIMESTAMP
               WHERE id = %s RETURNING *""",
            (status, approver_id, comment, request_id)
        )
        return cur.fetchone()

def get_request_by_id(request_id: int) -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute("SELECT * FROM leave_requests WHERE id = %s", (request_id,))
        return cur.fetchone()
