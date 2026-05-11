from typing import Optional, List
from app.core.database import get_cursor
from app.core.config import DEFAULT_PASSWORD
import bcrypt


def _hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def get_all_employees(department_id: Optional[int] = None, trang_thai: Optional[str] = None) -> List[dict]:
    with get_cursor() as cur:
        sql = """
            SELECT e.*,
                   d.ten_phong_ban AS phong_ban,
                   s.id   AS shift_id,
                   s.ten_ca,
                   s.gio_bat_dau::text AS gio_bat_dau,
                   s.gio_ket_thuc::text AS gio_ket_thuc,
                   (a.role = 'admin') AS is_admin
            FROM employees e
            LEFT JOIN departments d ON d.id = e.department_id
            LEFT JOIN employee_shifts es ON es.employee_id = e.id
            LEFT JOIN shifts s ON s.id = es.shift_id
            LEFT JOIN accounts a ON a.employee_id = e.id
            WHERE 1=1
        """
        params = []
        if department_id:
            sql += " AND e.department_id = %s"
            params.append(department_id)
        if trang_thai:
            sql += " AND e.trang_thai = %s"
            params.append(trang_thai)
        sql += " ORDER BY e.id"
        cur.execute(sql, params)
        return cur.fetchall()


def get_employee_by_id(employee_id: int) -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute(
            """
            SELECT e.*,
                   d.ten_phong_ban AS phong_ban,
                   s.id   AS shift_id,
                   s.ten_ca,
                   s.gio_bat_dau::text AS gio_bat_dau,
                   s.gio_ket_thuc::text AS gio_ket_thuc,
                   (a.role = 'admin') AS is_admin
            FROM employees e
            LEFT JOIN departments d ON d.id = e.department_id
            LEFT JOIN employee_shifts es ON es.employee_id = e.id
            LEFT JOIN shifts s ON s.id = es.shift_id
            LEFT JOIN accounts a ON a.employee_id = e.id
            WHERE e.id = %s
            """,
            (employee_id,)
        )
        return cur.fetchone()


def _generate_ma_nhan_vien() -> str:
    """Sinh mã nhân viên theo thời gian vào làm: DDMMYYYYHHmmss"""
    from datetime import datetime
    return datetime.now().strftime("%d%m%y%H%M%S")


def create_employee(data: dict) -> dict:
    with get_cursor() as cur:
        # Tự sinh mã nhân viên nếu không có
        ma_nhan_vien = data.get("ma_nhan_vien") or _generate_ma_nhan_vien()
        cur.execute(
            """INSERT INTO employees (ma_nhan_vien, ten_nhan_vien, email, department_id, chuc_vu, trang_thai, ngay_vao_lam, loai_lao_dong)
               VALUES (%s, %s, %s, %s, %s, 'active', %s, %s) RETURNING *""",
            (ma_nhan_vien, data["ten_nhan_vien"], data["email"],
             data.get("department_id"), data.get("chuc_vu", ""),
             data.get("ngay_vao_lam"), data.get("loai_lao_dong", "normal"))
        )
        employee = cur.fetchone()
        # Tạo tài khoản mặc định (username = mã NV viết thường)
        username = data.get("username") or ma_nhan_vien.lower()
        password_hash = _hash_password(DEFAULT_PASSWORD)
        cur.execute(
            """INSERT INTO accounts (employee_id, username, password_hash, role, is_active)
               VALUES (%s, %s, %s, 'user', TRUE)""",
            (employee["id"], username, password_hash)
        )
        return employee


def update_employee(employee_id: int, data: dict) -> Optional[dict]:
    # Loại bỏ các key không phải cột của bảng employees
    _non_columns = {"shift_id", "ma_nhan_vien", "is_admin", "ten_ca", "gio_bat_dau", "gio_ket_thuc"}
    fields = {k: v for k, v in data.items() if v is not None and k not in _non_columns}
    if not fields:
        return get_employee_by_id(employee_id)
    set_clause = ", ".join(f"{k} = %s" for k in fields)
    values = list(fields.values()) + [employee_id]
    with get_cursor() as cur:
        cur.execute(
            f"UPDATE employees SET {set_clause} WHERE id = %s RETURNING *",
            values
        )
        return cur.fetchone()


def is_admin_employee(employee_id: int) -> bool:
    """Kiểm tra nhân viên này có tài khoản role=admin hay không."""
    with get_cursor() as cur:
        cur.execute(
            "SELECT id FROM accounts WHERE employee_id = %s AND role = 'admin'",
            (employee_id,)
        )
        return cur.fetchone() is not None


def delete_employee(employee_id: int) -> bool:
    with get_cursor() as cur:
        cur.execute("DELETE FROM employees WHERE id = %s RETURNING id", (employee_id,))
        return cur.fetchone() is not None


def count_active_employees() -> int:
    with get_cursor() as cur:
        cur.execute("SELECT COUNT(*) as cnt FROM employees WHERE trang_thai = 'active'")
        row = cur.fetchone()
        return row["cnt"] if row else 0


def calculate_annual_leave(employee: dict) -> dict:
    """
    Tính số ngày phép năm theo quy định 2026:
    - 12 ngày: bình thường
    - 14 ngày: nặng nhọc/người khuyết tật/chưa thành niên
    - 16 ngày: đặc biệt nặng nhọc
    - Thâm niên: cứ 5 năm được +1 ngày
    - Tỷ lệ: (Ngày chuẩn + Thâm niên) / 12 * Số tháng thực tế
    """
    from datetime import date
    ngay_vao = employee.get("ngay_vao_lam") or date.today()
    loai = employee.get("loai_lao_dong") or "normal"
    
    # Ngày chuẩn
    base_days = 12
    if loai == "heavy":
        base_days = 14
    elif loai == "special":
        base_days = 16
        
    # Thâm niên
    today = date.today()
    years = (today - ngay_vao).days // 365
    seniority_days = years // 5
    
    # Tổng ngày phép năm hiện tại (nếu làm đủ 12 tháng)
    total_allowed = base_days + seniority_days
    
    # Tính theo tháng thực tế trong năm hiện tại
    start_of_year = date(today.year, 1, 1)
    effective_start = max(ngay_vao, start_of_year)
    months_worked = (today.year - effective_start.year) * 12 + (today.month - effective_start.month) + 1
    if months_worked > 12: months_worked = 12
    
    accrued_days = round((total_allowed / 12) * months_worked, 1)
    
    return {
        "base_days": base_days,
        "seniority_days": seniority_days,
        "total_allowed": total_allowed,
        "accrued_days": accrued_days,
        "months_worked": months_worked
    }
