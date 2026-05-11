from typing import Optional, List
from datetime import date, datetime, timedelta
from app.core.database import get_cursor
from app.core.config import GIO_VAO_CHUAN, GIO_RA_CHUAN


def _check_late_status(check_in_time: datetime, employee_id: int) -> str:
    from app.repositories import shift_repo
    shifts = shift_repo.get_employee_shifts(employee_id)
    gio_vao = shifts[0]["gio_bat_dau"] if shifts else GIO_VAO_CHUAN
    
    fmt = "%Y-%m-%d %H:%M:%S" if len(gio_vao) > 5 else "%Y-%m-%d %H:%M"
    std_time = datetime.strptime(
        f"{check_in_time.date()} {gio_vao}", fmt
    ).replace(tzinfo=check_in_time.tzinfo)
    return "late" if check_in_time.strftime("%H:%M") > std_time.strftime("%H:%M") else "normal"


def get_today_record(employee_id: int) -> Optional[dict]:
    with get_cursor() as cur:
        cur.execute(
            "SELECT * FROM attendance WHERE employee_id = %s AND ngay = CURRENT_DATE",
            (employee_id,)
        )
        return cur.fetchone()


def check_in(employee_id: int) -> dict:
    existing = get_today_record(employee_id)
    if existing:
        raise ValueError("Nhân viên đã check-in hôm nay")
    now = datetime.now()
    status = _check_late_status(now, employee_id)
    with get_cursor() as cur:
        cur.execute(
            """INSERT INTO attendance (employee_id, ngay, check_in, trang_thai)
               VALUES (%s, CURRENT_DATE, %s, %s) RETURNING *""",
            (employee_id, now, status)
        )
        return cur.fetchone()


def check_out(employee_id: int) -> dict:
    existing = get_today_record(employee_id)
    if not existing:
        raise ValueError("Nhân viên chưa check-in hôm nay")
    if existing["check_out"]:
        raise ValueError("Nhân viên đã check-out hôm nay")
    now = datetime.now()
    check_in_time = existing["check_in"]
    tong_gio = round((now - check_in_time).total_seconds() / 3600, 2)

    # Kiểm tra checkout sớm
    from app.repositories import shift_repo
    shifts = shift_repo.get_employee_shifts(employee_id)
    gio_ra = shifts[0]["gio_ket_thuc"] if shifts else GIO_RA_CHUAN
    
    fmt = "%Y-%m-%d %H:%M:%S" if len(gio_ra) > 5 else "%Y-%m-%d %H:%M"
    std_out = datetime.strptime(
        f"{now.date()} {gio_ra}", fmt
    )
    status = existing["trang_thai"] or "normal"
    
    # So sánh thời gian (chỉ lấy giờ và phút để tránh sai lệch nhỏ)
    now_time = now.strftime("%H:%M")
    std_out_time = std_out.strftime("%H:%M")
    
    if now_time < std_out_time:
        # Về sớm
        if status == "normal":
            status = "early_out"
        elif status == "late":
            status = "late_early"
    elif now_time > std_out_time:
        # Về muộn (tùy chọn: có thể giữ nguyên normal hoặc đánh dấu late_out)
        # Ở đây ta giữ nguyên logic nếu là normal/late, 
        # nhưng nếu muốn có thể thêm trạng thái mới.
        pass

    with get_cursor() as cur:
        cur.execute(
            """UPDATE attendance
               SET check_out = %s, tong_gio = %s, trang_thai = %s
               WHERE employee_id = %s AND ngay = CURRENT_DATE RETURNING *""",
            (now, tong_gio, status, employee_id)
        )
        return cur.fetchone()


def get_history(
    employee_id: Optional[int] = None,
    from_date: Optional[date] = None,
    to_date: Optional[date] = None,
    trang_thai: Optional[str] = None
) -> List[dict]:
    sql = """SELECT a.*, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban AS phong_ban, s.ten_ca, s.gio_bat_dau::varchar, s.gio_ket_thuc::varchar
             FROM attendance a
             JOIN employees e ON a.employee_id = e.id
             LEFT JOIN departments d ON d.id = e.department_id
             LEFT JOIN employee_shifts es ON es.employee_id = e.id
             LEFT JOIN shifts s ON s.id = es.shift_id
             WHERE 1=1"""
    params = []
    if employee_id:
        sql += " AND a.employee_id = %s"
        params.append(employee_id)
    if from_date:
        sql += " AND a.ngay >= %s"
        params.append(from_date)
    if to_date:
        sql += " AND a.ngay <= %s"
        params.append(to_date)
    if trang_thai:
        sql += " AND a.trang_thai = %s"
        params.append(trang_thai)
    sql += " ORDER BY a.ngay DESC, e.ten_nhan_vien"
    with get_cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()


def get_not_checked_in_today() -> List[dict]:
    with get_cursor() as cur:
        cur.execute(
            """SELECT e.* FROM employees e
               LEFT JOIN departments d ON d.id = e.department_id
               WHERE e.trang_thai = 'active'
               AND e.id NOT IN (
                   SELECT employee_id FROM attendance WHERE ngay = CURRENT_DATE 
               )
               ORDER BY e.ten_nhan_vien"""
        )
        return cur.fetchall()

def get_dashboard_stats() -> dict:
    with get_cursor() as cur:
        cur.execute("""
            SELECT 
                (SELECT COUNT(*) FROM employees e JOIN accounts a ON e.id = a.employee_id WHERE e.trang_thai = 'active' AND a.role != 'admin') as tong_nv,
                (SELECT COUNT(*) FROM attendance a JOIN employees e ON a.employee_id = e.id JOIN accounts acc ON e.id = acc.employee_id WHERE a.ngay = CURRENT_DATE AND a.check_in IS NOT NULL AND acc.role != 'admin') as dang_lam,
                (SELECT COALESCE(SUM(a.tong_gio), 0) FROM attendance a JOIN employees e ON a.employee_id = e.id JOIN accounts acc ON e.id = acc.employee_id WHERE a.ngay = CURRENT_DATE AND acc.role != 'admin') as tong_gio
        """)
        row = cur.fetchone()
        tong_nv = row["tong_nv"]
        dang_lam = row["dang_lam"]
        
        return {
            "tong_nhan_vien": tong_nv,
            "dang_lam_hom_nay": dang_lam,
            "nghi_hom_nay": max(0, tong_nv - dang_lam),
            "tong_gio_hom_nay": float(row["tong_gio"])
        }


def get_personal_report(employee_id: int, from_date: Optional[date] = None, to_date: Optional[date] = None) -> dict:
    params_base = [employee_id]
    date_filter = " AND ngay >= %s AND ngay <= %s" if (from_date and to_date) else ""
    if from_date and to_date:
        params_base += [from_date, to_date]
    with get_cursor() as cur:
        cur.execute(
            f"SELECT COUNT(*) as cnt FROM attendance WHERE employee_id = %s {date_filter} AND check_in IS NOT NULL",
            params_base
        )
        tong_ngay = cur.fetchone()["cnt"]

        cur.execute(
            f"SELECT COALESCE(SUM(tong_gio), 0) as total FROM attendance WHERE employee_id = %s {date_filter}",
            params_base
        )
        tong_gio = float(cur.fetchone()["total"])

        cur.execute(
            f"SELECT COUNT(*) as cnt FROM attendance WHERE employee_id = %s {date_filter} AND trang_thai LIKE %s",
            params_base + ['late%']
        )
        di_muon = cur.fetchone()["cnt"]

        cur.execute("SELECT ten_nhan_vien, ma_nhan_vien FROM employees WHERE id = %s", (employee_id,))
        emp = cur.fetchone()

        return {
            "employee_id": employee_id,
            "ten_nhan_vien": emp["ten_nhan_vien"] if emp else "",
            "ma_nhan_vien": emp["ma_nhan_vien"] if emp else "",
            "tong_ngay_lam": tong_ngay,
            "tong_gio_lam": tong_gio,
            "so_lan_di_muon": di_muon,
            "so_ngay_nghi": 0
        }


def get_all_report(from_date: Optional[date] = None, to_date: Optional[date] = None) -> List[dict]:
    date_filter = " AND a.ngay >= %s AND a.ngay <= %s" if (from_date and to_date) else ""
    params = []
    if from_date and to_date:
        params = [from_date, to_date]
    with get_cursor() as cur:
        cur.execute(
            f"""SELECT e.id as employee_id, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban AS phong_ban,
                   COUNT(a.id) FILTER (WHERE a.check_in IS NOT NULL) as tong_ngay_lam,
                   COALESCE(SUM(a.tong_gio), 0) as tong_gio_lam,
                   COUNT(a.id) FILTER (WHERE a.trang_thai LIKE %s) as so_lan_di_muon
                FROM employees e
                JOIN accounts acc ON e.id = acc.employee_id AND acc.role != 'admin'
                LEFT JOIN departments d ON d.id = e.department_id
                LEFT JOIN attendance a ON a.employee_id = e.id {date_filter}
                WHERE e.trang_thai = 'active'
                GROUP BY e.id, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban
                ORDER BY tong_gio_lam DESC""",
            ['late%'] + params
        )
        rows = cur.fetchall()
        result = []
        for r in rows:
            result.append({
                "employee_id": r["employee_id"],
                "ten_nhan_vien": r["ten_nhan_vien"],
                "ma_nhan_vien": r["ma_nhan_vien"],
                "phong_ban": r["phong_ban"],
                "tong_ngay_lam": r["tong_ngay_lam"],
                "tong_gio_lam": float(r["tong_gio_lam"]),
                "so_lan_di_muon": r["so_lan_di_muon"],
                "so_ngay_nghi": 0
            })
        return result


def get_export_data(employee_id: Optional[int] = None, from_date: Optional[date] = None, to_date: Optional[date] = None) -> List[dict]:
    return get_history(employee_id=employee_id, from_date=from_date, to_date=to_date)


def get_checked_in_today() -> List[dict]:
    with get_cursor() as cur:
        cur.execute("""
            SELECT e.id, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban as phong_ban, 
                   a.check_in, a.check_out, a.trang_thai, a.tong_gio,
                   s.ten_ca, s.gio_bat_dau::text as gio_bat_dau, s.gio_ket_thuc::text as gio_ket_thuc
            FROM employees e
            JOIN accounts acc ON e.id = acc.employee_id AND acc.role != 'admin'
            LEFT JOIN departments d ON d.id = e.department_id
            LEFT JOIN employee_shifts es ON es.employee_id = e.id
            LEFT JOIN shifts s ON s.id = es.shift_id
            JOIN attendance a ON a.employee_id = e.id AND a.ngay = CURRENT_DATE AND a.check_in IS NOT NULL
            WHERE e.trang_thai = 'active'
            ORDER BY a.check_in
        """)
        return [dict(row) for row in cur.fetchall()]


def get_not_checked_in_today() -> List[dict]:
    with get_cursor() as cur:
        cur.execute("""
            SELECT e.id, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban as phong_ban,
                   s.ten_ca, s.gio_bat_dau::text as gio_bat_dau, s.gio_ket_thuc::text as gio_ket_thuc
            FROM employees e
            JOIN accounts acc ON e.id = acc.employee_id AND acc.role != 'admin'
            LEFT JOIN departments d ON d.id = e.department_id
            LEFT JOIN employee_shifts es ON es.employee_id = e.id
            LEFT JOIN shifts s ON s.id = es.shift_id
            LEFT JOIN attendance a ON a.employee_id = e.id AND a.ngay = CURRENT_DATE
            WHERE e.trang_thai = 'active' 
            AND (a.id IS NULL OR a.check_in IS NULL)
            AND e.id NOT IN (
                SELECT employee_id FROM leave_requests 
                WHERE status = 'approved' AND CURRENT_DATE BETWEEN start_date AND end_date
            )
            ORDER BY e.ten_nhan_vien
        """)
        return [dict(row) for row in cur.fetchall()]


def get_checked_out_today() -> List[dict]:
    with get_cursor() as cur:
        cur.execute("""
            SELECT e.id, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban as phong_ban, 
                   a.check_in, a.check_out, a.trang_thai, a.tong_gio,
                   s.ten_ca, s.gio_bat_dau::text as gio_bat_dau, s.gio_ket_thuc::text as gio_ket_thuc
            FROM employees e
            JOIN accounts acc ON e.id = acc.employee_id AND acc.role != 'admin'
            LEFT JOIN departments d ON d.id = e.department_id
            LEFT JOIN employee_shifts es ON es.employee_id = e.id
            LEFT JOIN shifts s ON s.id = es.shift_id
            JOIN attendance a ON a.employee_id = e.id AND a.ngay = CURRENT_DATE AND a.check_out IS NOT NULL
            WHERE e.trang_thai = 'active'
            ORDER BY a.check_out
        """)
        return [dict(row) for row in cur.fetchall()]


def get_not_checked_out_today() -> List[dict]:
    with get_cursor() as cur:
        cur.execute("""
            SELECT e.id, e.ten_nhan_vien, e.ma_nhan_vien, d.ten_phong_ban as phong_ban, a.check_in,
                   s.ten_ca, s.gio_bat_dau::text as gio_bat_dau, s.gio_ket_thuc::text as gio_ket_thuc
            FROM employees e
            JOIN accounts acc ON e.id = acc.employee_id AND acc.role != 'admin'
            LEFT JOIN departments d ON d.id = e.department_id
            LEFT JOIN employee_shifts es ON es.employee_id = e.id
            LEFT JOIN shifts s ON s.id = es.shift_id
            JOIN attendance a ON a.employee_id = e.id AND a.ngay = CURRENT_DATE AND a.check_in IS NOT NULL AND a.check_out IS NULL
            WHERE e.trang_thai = 'active'
            ORDER BY a.check_in
        """)
        return [dict(row) for row in cur.fetchall()]


def get_dashboard_new_employees() -> List[dict]:
    with get_cursor() as cur:
        cur.execute("""
            SELECT e.id, e.ten_nhan_vien, e.ngay_tao
            FROM employees e
            JOIN accounts acc ON e.id = acc.employee_id AND acc.role != 'admin'
            WHERE e.trang_thai = 'active'
            ORDER BY e.ngay_tao DESC
            LIMIT 10
        """)
        return [dict(row) for row in cur.fetchall()]


def get_dashboard_chart_data() -> dict:
    result = {"labels": [], "data": []}
    today = date.today()
    with get_cursor() as cur:
        for i in range(6, -1, -1):
            d = today - timedelta(days=i)
            result["labels"].append(d.strftime("%d/%m"))
            cur.execute("""
                SELECT COUNT(*) as cnt
                FROM attendance a
                JOIN employees e ON a.employee_id = e.id
                JOIN accounts acc ON e.id = acc.employee_id AND acc.role != 'admin'
                WHERE a.ngay = %s AND a.check_in IS NOT NULL
            """, (d,))
            result["data"].append(cur.fetchone()["cnt"])
    return result


def update_explanation(record_id: int, giai_trinh: str) -> bool:
    with get_cursor() as cur:
        cur.execute(
            "UPDATE attendance SET giai_trinh = %s WHERE id = %s RETURNING id",
            (giai_trinh, record_id)
        )
        return cur.fetchone() is not None


def update_approval(record_id: int, status: bool) -> bool:
    with get_cursor() as cur:
        cur.execute(
            "UPDATE attendance SET admin_duyet_bat_thuong = %s WHERE id = %s RETURNING id",
            (status, record_id)
        )
        return cur.fetchone() is not None
