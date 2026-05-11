from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app.services import employee_service

router = APIRouter(prefix="/employees", tags=["employees"])


@router.get("/", response_model=List[dict])
def list_employees(
    department_id: Optional[int] = Query(None),
    trang_thai: Optional[str] = Query(None)
):
    return employee_service.list_employees(department_id=department_id, trang_thai=trang_thai)


@router.get("/count-active")
def count_active():
    return {"count": employee_service.count_active()}


@router.get("/{employee_id}", response_model=dict)
def get_employee(employee_id: int):
    try:
        return employee_service.get_employee(employee_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", response_model=dict, status_code=201)
def create_employee(data: EmployeeCreate):
    try:
        return employee_service.create_employee(data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{employee_id}", response_model=dict)
def update_employee(employee_id: int, data: EmployeeUpdate):
    try:
        return employee_service.update_employee(employee_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{employee_id}")
def delete_employee(employee_id: int):
    try:
        employee_service.delete_employee(employee_id)
        return {"message": "Xóa nhân viên thành công"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/{employee_id}/leave-balance")
def get_leave_balance(employee_id: int):
    try:
        return employee_service.get_leave_balance(employee_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
