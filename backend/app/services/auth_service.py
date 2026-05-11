from app.repositories import account_repo, log_repo
from app.schemas.auth import LoginRequest, ChangePasswordRequest


def login(data: LoginRequest) -> dict:
    account = account_repo.get_account_by_username(data.username)
    if not account:
        raise ValueError("Tên đăng nhập không đúng")
    if not account_repo.verify_password(data.password, account["password_hash"]):
        raise ValueError("Mật khẩu không đúng")
    log_repo.add_log(account["employee_id"], "LOGIN", f"Đăng nhập: {data.username}")
    return {
        "id": account["id"],
        "employee_id": account["employee_id"],
        "username": account["username"],
        "role": account["role"],
        "ten_nhan_vien": account["ten_nhan_vien"],
        "ma_nhan_vien": account["ma_nhan_vien"],
        "phong_ban": account["phong_ban"],
    }


def reset_password(employee_id: int, new_password=None) -> bool:
    ok = account_repo.reset_password(employee_id, new_password)
    if not ok:
        raise ValueError(f"Không tìm thấy tài khoản nhân viên {employee_id}")
    log_repo.add_log(employee_id, "RESET_PASSWORD", "Reset mật khẩu")
    return True


def change_password(data: ChangePasswordRequest) -> bool:
    """Người dùng đổi mật khẩu: kiểm tra mk cũ trước."""
    account = account_repo.get_account_by_employee_id(data.employee_id)
    if not account:
        raise ValueError("Không tìm thấy tài khoản")
    if not account_repo.verify_password(data.old_password, account["password_hash"]):
        raise ValueError("Mật khẩu cũ không đúng")
    if len(data.new_password) < 6:
        raise ValueError("Mật khẩu mới phải từ 6 ký tự trở lên")
    ok = account_repo.reset_password(data.employee_id, data.new_password)
    log_repo.add_log(data.employee_id, "CHANGE_PASSWORD", "Đổi mật khẩu")
    return ok
