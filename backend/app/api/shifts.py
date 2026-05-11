from fastapi import APIRouter, HTTPException
from app.schemas.shift import ShiftCreate, ShiftResponse, AssignShiftRequest
from app.services import shift_service
from typing import List

router = APIRouter(prefix="/shifts", tags=["shifts"])


@router.get("/", response_model=List[dict])
def list_shifts():
    return shift_service.list_shifts()


@router.post("/", response_model=dict, status_code=201)
def create_shift(data: ShiftCreate):
    try:
        return shift_service.create_shift(data.model_dump())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/assign")
def assign_shift(data: AssignShiftRequest):
    try:
        shift_service.assign_shift(data.employee_id, data.shift_id)
        return {"message": "Gán ca thành công"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{employee_id}/employee")
def get_employee_shifts(employee_id: int):
    return shift_service.get_employee_shifts(employee_id)
