from typing import Optional, List
from app.core.database import get_cursor


def get_all_shifts() -> List[dict]:
    with get_cursor() as cur:
        cur.execute("SELECT * FROM shifts ORDER BY gio_bat_dau")
        rows = cur.fetchall()
        result = []
        for r in rows:
            result.append({
                "id": r["id"],
                "ten_ca": r["ten_ca"],
                "gio_bat_dau": str(r["gio_bat_dau"]),
                "gio_ket_thuc": str(r["gio_ket_thuc"]),
            })
        return result


def get_shift_by_id(shift_id: int) -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute("SELECT * FROM shifts WHERE id = %s", (shift_id,))
        r = cur.fetchone()
        if not r:
            return None
        return {
            "id": r["id"],
            "ten_ca": r["ten_ca"],
            "gio_bat_dau": str(r["gio_bat_dau"]),
            "gio_ket_thuc": str(r["gio_ket_thuc"]),
        }


def create_shift(data: dict) -> dict:
    with get_cursor() as cur:
        cur.execute(
            "INSERT INTO shifts (ten_ca, gio_bat_dau, gio_ket_thuc) VALUES (%s, %s, %s) RETURNING *",
            (data["ten_ca"], data["gio_bat_dau"], data["gio_ket_thuc"])
        )
        r = cur.fetchone()
        return {"id": r["id"], "ten_ca": r["ten_ca"],
                "gio_bat_dau": str(r["gio_bat_dau"]),
                "gio_ket_thuc": str(r["gio_ket_thuc"])}


def assign_shift(employee_id: int, shift_id: int) -> bool:
    with get_cursor() as cur:
        cur.execute(
            """INSERT INTO employee_shifts (employee_id, shift_id)
               VALUES (%s, %s) ON CONFLICT DO NOTHING RETURNING id""",
            (employee_id, shift_id)
        )
        return cur.fetchone() is not None


def set_employee_shift(employee_id: int, shift_id: int) -> bool:
    """Đặt 1 ca làm duy nhất cho nhân viên (xóa ca cũ, gán ca mới)."""
    with get_cursor() as cur:
        # Xóa tất cả ca hiện tại
        cur.execute("DELETE FROM employee_shifts WHERE employee_id = %s", (employee_id,))
        # Gán ca mới
        cur.execute(
            """INSERT INTO employee_shifts (employee_id, shift_id)
               VALUES (%s, %s) RETURNING id""",
            (employee_id, shift_id)
        )
        return cur.fetchone() is not None


def get_employee_shifts(employee_id: int) -> List[dict]:
    with get_cursor() as cur:
        cur.execute(
            """SELECT s.id, s.ten_ca, s.gio_bat_dau::text, s.gio_ket_thuc::text
               FROM shifts s
               JOIN employee_shifts es ON es.shift_id = s.id
               WHERE es.employee_id = %s""",
            (employee_id,)
        )
        return cur.fetchall()
