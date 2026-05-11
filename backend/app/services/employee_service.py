from typing import Optional, List
from app.repositories import employee_repo, log_repo, shift_repo
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


def list_employees(department_id: Optional[int] = None, trang_thai: Optional[str] = None) -> List[dict]:
    return employee_repo.get_all_employees(department_id=department_id, trang_thai=trang_thai)


def get_employee(employee_id: int) -> dict:
    emp = employee_repo.get_employee_by_id(employee_id)
    if not emp:
        raise ValueError(f"Không tìm thấy nhân viên ID {employee_id}")
    return emp


def create_employee(data: EmployeeCreate) -> dict:
    emp = employee_repo.create_employee(data.model_dump())
    # Gán ca làm nếu có
    if data.shift_id:
        shift_repo.set_employee_shift(emp["id"], data.shift_id)
    log_repo.add_log(emp["id"], "CREATE_EMPLOYEE", f"Tạo nhân viên {emp['ma_nhan_vien']}")
    return emp


def update_employee(employee_id: int, data: EmployeeUpdate) -> dict:
    update_data = data.model_dump(exclude_none=True)
    shift_id = update_data.pop("shift_id", None)
    emp = employee_repo.update_employee(employee_id, update_data)
    if not emp:
        raise ValueError(f"Không tìm thấy nhân viên ID {employee_id}")
    # Cập nhật ca làm nếu có thay đổi
    if shift_id is not None:
        shift_repo.set_employee_shift(employee_id, shift_id)
    log_repo.add_log(employee_id, "UPDATE_EMPLOYEE", f"Cập nhật nhân viên {employee_id}")
    return emp


def delete_employee(employee_id: int) -> bool:
    # Không cho xóa tài khoản admin
    if employee_repo.is_admin_employee(employee_id):
        raise ValueError("Không thể xóa tài khoản quản trị viên (admin)")
    ok = employee_repo.delete_employee(employee_id)
    if not ok:
        raise ValueError(f"Không tìm thấy nhân viên ID {employee_id}")
    log_repo.add_log(None, "DELETE_EMPLOYEE", f"Xóa nhân viên {employee_id}")
    return True


def count_active() -> int:
    return employee_repo.count_active_employees()


def get_leave_balance(employee_id: int) -> dict:
    emp = employee_repo.get_employee_by_id(employee_id)
    if not emp:
        raise ValueError("Không tìm thấy nhân viên")
    return employee_repo.calculate_annual_leave(emp)
