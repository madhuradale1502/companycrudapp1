from pydantic import BaseModel

class DepartmentBase(BaseModel):
    name: str
    location: str | None = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(DepartmentBase):
    pass

class DepartmentOut(DepartmentBase):
    id: int
    class Config:
        orm_mode = True
