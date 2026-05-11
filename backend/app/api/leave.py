from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from app.schemas.leave import LeaveRequestCreate, LeaveRequestResponse
from app.repositories import leave_repo

router = APIRouter(prefix="/leave", tags=["leave"])

@router.post("/", response_model=LeaveRequestResponse)
def create_request(data: LeaveRequestCreate):
    return leave_repo.create_leave_request(
        data.employee_id, data.start_date, data.end_date, data.reason
    )

@router.get("/me", response_model=List[LeaveRequestResponse])
def get_my_requests(employee_id: int = Query(...)):
    return leave_repo.get_employee_leave_requests(employee_id)

@router.get("/all", response_model=List[LeaveRequestResponse])
def get_all_requests(status: Optional[str] = Query(None)):
    # Bỏ qua kiểm tra role để đơn giản hóa theo kiến trúc hiện tại của app
    return leave_repo.get_all_leave_requests(status)

@router.patch("/{request_id}/approve", response_model=LeaveRequestResponse)
def approve_request(request_id: int, approver_id: int = Query(...), comment: Optional[str] = ""):
    result = leave_repo.update_leave_status(request_id, "approved", approver_id, comment)
    if not result:
        raise HTTPException(status_code=404, detail="Không tìm thấy yêu cầu")
    return result

@router.patch("/{request_id}/reject", response_model=LeaveRequestResponse)
def reject_request(request_id: int, approver_id: int = Query(...), comment: Optional[str] = ""):
    result = leave_repo.update_leave_status(request_id, "rejected", approver_id, comment)
    if not result:
        raise HTTPException(status_code=404, detail="Không tìm thấy yêu cầu")
    return result
