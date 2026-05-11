from fastapi import APIRouter
from app.services import attendance_service

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/")
def dashboard():
    return attendance_service.get_dashboard_stats()

@router.get("/chart-data")
def chart_data():
    return attendance_service.get_dashboard_chart_data()

@router.get("/new-employees")
def new_employees():
    return attendance_service.get_dashboard_new_employees()
