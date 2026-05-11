from pydantic import BaseModel
from typing import Optional


class PersonalReport(BaseModel):
    employee_id: int
    ten_nhan_vien: str
    ma_nhan_vien: str
    tong_ngay_lam: int
    tong_gio_lam: float
    so_lan_di_muon: int
    so_ngay_nghi: int


class DashboardResponse(BaseModel):
    tong_nhan_vien: int
    dang_lam_hom_nay: int
    nghi_hom_nay: int
    tong_gio_hom_nay: float
