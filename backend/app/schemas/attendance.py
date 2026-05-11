from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime


class CheckInRequest(BaseModel):
    employee_id: int


class CheckOutRequest(BaseModel):
    employee_id: int


class AttendanceResponse(BaseModel):
    id: int
    employee_id: int
    ten_nhan_vien: Optional[str] = None
    ma_nhan_vien: Optional[str] = None
    ngay: date
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None
    tong_gio: Optional[float] = 0
    trang_thai: str
    ghi_chu: Optional[str] = ""


class AttendanceFilter(BaseModel):
    employee_id: Optional[int] = None
    from_date: Optional[date] = None
    to_date: Optional[date] = None
    trang_thai: Optional[str] = None
