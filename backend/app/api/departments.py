from fastapi import APIRouter
from app.services import department_service
from app.schemas.department import DepartmentCreate

router = APIRouter(prefix="/departments", tags=["departments"])

@router.get("/")
def get_departments():
    return department_service.get_all_departments()

@router.post("/")
def create_department(data: DepartmentCreate):
    return department_service.create_department(data)

@router.put("/{dep_id}")
def update_department(dep_id: int, data: DepartmentCreate):
    res = department_service.update_department(dep_id, data)
    if not res:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Không tìm thấy phòng ban")
    return res

@router.delete("/{dep_id}")
def delete_department(dep_id: int):
    success = department_service.delete_department(dep_id)
    if not success:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Không tìm thấy phòng ban")
    return {"message": "Đã xóa"}
