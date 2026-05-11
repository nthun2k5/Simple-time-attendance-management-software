from typing import Optional
from datetime import date
from app.repositories import attendance_repo, log_repo


def check_in(employee_id: int) -> dict:
    record = attendance_repo.check_in(employee_id)
    log_repo.add_log(employee_id, "CHECK_IN", f"Check-in lúc {record['check_in']}")
    return record


def check_out(employee_id: int) -> dict:
    record = attendance_repo.check_out(employee_id)
    log_repo.add_log(employee_id, "CHECK_OUT", f"Check-out lúc {record['check_out']}, tổng giờ: {record['tong_gio']}")
    return record


def get_history(employee_id=None, from_date=None, to_date=None, trang_thai=None):
    return attendance_repo.get_history(employee_id, from_date, to_date, trang_thai)


def get_today(employee_id: int) -> Optional[dict]:
    return attendance_repo.get_today_record(employee_id)


def get_not_checked_in_today():
    return attendance_repo.get_not_checked_in_today()


def get_checked_in_today():
    return attendance_repo.get_checked_in_today()


def get_checked_out_today():
    return attendance_repo.get_checked_out_today()


def get_not_checked_out_today():
    return attendance_repo.get_not_checked_out_today()


def get_dashboard_stats() -> dict:
    return attendance_repo.get_dashboard_stats()


def get_dashboard_new_employees():
    return attendance_repo.get_dashboard_new_employees()


def get_dashboard_chart_data() -> dict:
    return attendance_repo.get_dashboard_chart_data()


def get_personal_report(employee_id: int, from_date=None, to_date=None) -> dict:
    return attendance_repo.get_personal_report(employee_id, from_date, to_date)


def get_all_report(from_date=None, to_date=None):
    return attendance_repo.get_all_report(from_date, to_date)


def get_export_data(employee_id=None, from_date=None, to_date=None):
    return attendance_repo.get_export_data(employee_id, from_date, to_date)

def update_explanation(record_id: int, giai_trinh: str):
    return attendance_repo.update_explanation(record_id, giai_trinh)


def update_approval(record_id: int, status: bool):
    return attendance_repo.update_approval(record_id, status)
