from fastapi import APIRouter, Query
from typing import Optional
from datetime import date
from app.services import attendance_service

router = APIRouter(prefix="/report", tags=["report"])


@router.get("/me")
def personal_report(
    employee_id: int = Query(...),
    from_date: Optional[date] = Query(None),
    to_date: Optional[date] = Query(None)
):
    return attendance_service.get_personal_report(employee_id, from_date, to_date)


@router.get("/all")
def all_report(
    from_date: Optional[date] = Query(None),
    to_date: Optional[date] = Query(None)
):
    return attendance_service.get_all_report(from_date, to_date)
