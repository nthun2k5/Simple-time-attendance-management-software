from pydantic import BaseModel
from typing import Optional

class DepartmentBase(BaseModel):
    ten_phong_ban: str
    mo_ta: Optional[str] = ""

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentOut(DepartmentBase):
    id: int
