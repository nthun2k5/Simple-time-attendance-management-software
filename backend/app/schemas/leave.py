from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional, List

class LeaveRequestBase(BaseModel):
    start_date: date
    end_date: date
    reason: str

class LeaveRequestCreate(LeaveRequestBase):
    employee_id: int

class LeaveRequestUpdate(BaseModel):
    status: str
    comment: Optional[str] = None

class LeaveRequestResponse(LeaveRequestBase):
    id: int
    employee_id: int
    ten_nhan_vien: Optional[str] = None
    ma_nhan_vien: Optional[str] = None
    status: str
    comment: Optional[str] = None
    approver_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
