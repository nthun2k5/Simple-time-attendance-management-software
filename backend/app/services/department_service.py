from typing import List
from app.repositories import department_repo
from app.schemas.department import DepartmentCreate

def get_all_departments() -> List[dict]:
    return department_repo.get_all()

def create_department(data: DepartmentCreate) -> dict:
    return department_repo.create(data)

def update_department(dep_id: int, data: DepartmentCreate) -> dict:
    return department_repo.update(dep_id, data)

def delete_department(dep_id: int) -> bool:
    return department_repo.delete(dep_id)
