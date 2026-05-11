from pydantic import BaseModel
from typing import Optional
from datetime import time


class ShiftCreate(BaseModel):
    ten_ca: str
    gio_bat_dau: str
    gio_ket_thuc: str


class ShiftUpdate(BaseModel):
    ten_ca: Optional[str] = None
    gio_bat_dau: Optional[str] = None
    gio_ket_thuc: Optional[str] = None


class ShiftResponse(BaseModel):
    id: int
    ten_ca: str
    gio_bat_dau: str
    gio_ket_thuc: str


class AssignShiftRequest(BaseModel):
    employee_id: int
    shift_id: int
