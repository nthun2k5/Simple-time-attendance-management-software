from pydantic import BaseModel
from typing import Optional


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    id: int
    employee_id: int
    username: str
    role: str
    ten_nhan_vien: str
    ma_nhan_vien: str
    phong_ban: str


class ResetPasswordRequest(BaseModel):
    employee_id: int
    new_password: Optional[str] = None


class ChangePasswordRequest(BaseModel):
    employee_id: int
    old_password: str
    new_password: str
