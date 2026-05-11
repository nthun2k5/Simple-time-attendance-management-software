from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
from datetime import datetime


class EmployeeCreate(BaseModel):
    ma_nhan_vien: Optional[str] = None   # Nếu None → tự sinh ở backend
    ten_nhan_vien: str
    email: str
    department_id: Optional[int] = None
    chuc_vu: Optional[str] = ""
    shift_id: Optional[int] = None       # Ca làm (được gán lúc tạo)

    @field_validator("ten_nhan_vien")
    @classmethod
    def ten_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Tên nhân viên không được để trống")
        return v.strip()


class EmployeeUpdate(BaseModel):
    ten_nhan_vien: Optional[str] = None
    email: Optional[str] = None
    department_id: Optional[int] = None
    chuc_vu: Optional[str] = None
    trang_thai: Optional[str] = None
    shift_id: Optional[int] = None       # Ca làm


class EmployeeResponse(BaseModel):
    id: int
    ma_nhan_vien: str
    ten_nhan_vien: str
    email: str
    department_id: Optional[int] = None
    phong_ban: Optional[str] = ""
    chuc_vu: str
    trang_thai: str
    ngay_tao: Optional[datetime] = None
