from typing import List, Optional
from app.core.database import get_cursor
from app.schemas.department import DepartmentCreate

def get_all() -> List[dict]:
    with get_cursor() as cur:
        cur.execute("SELECT * FROM departments ORDER BY id ASC")
        return cur.fetchall()

def get_by_id(dep_id: int) -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute("SELECT * FROM departments WHERE id = %s", (dep_id,))
        return cur.fetchone()

def create(repo_data: DepartmentCreate) -> dict:
    with get_cursor() as cur:
        cur.execute(
            """INSERT INTO departments (ten_phong_ban, mo_ta) 
               VALUES (%s, %s) RETURNING *""",
            (repo_data.ten_phong_ban, repo_data.mo_ta)
        )
        return cur.fetchone()

def update(dep_id: int, repo_data: DepartmentCreate) -> dict:
    with get_cursor() as cur:
        cur.execute(
            """UPDATE departments SET ten_phong_ban = %s, mo_ta = %s
               WHERE id = %s RETURNING *""",
            (repo_data.ten_phong_ban, repo_data.mo_ta, dep_id)
        )
        return cur.fetchone()

def delete(dep_id: int) -> bool:
    with get_cursor() as cur:
        cur.execute("DELETE FROM departments WHERE id = %s", (dep_id,))
        return cur.rowcount > 0
