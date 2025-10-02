from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas, crud, database

router = APIRouter(prefix="/departments", tags=["Departments"])
get_db = database.get_db

@router.post("/", response_model=schemas.DepartmentOut)
def create_department(department: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    return crud.create_department(db, department)

@router.get("/", response_model=list[schemas.DepartmentOut])
def read_departments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_departments(db, skip, limit)

@router.get("/{department_id}", response_model=schemas.DepartmentOut)
def read_department(department_id: int, db: Session = Depends(get_db)):
    db_department = crud.get_department(db, department_id)
    if not db_department:
        raise HTTPException(status_code=404, detail="Department not found")
    return db_department

@router.put("/{department_id}", response_model=schemas.DepartmentOut)
def update_department(department_id: int, updates: schemas.DepartmentUpdate, db: Session = Depends(get_db)):
    db_department = crud.update_department(db, department_id, updates)
    if not db_department:
        raise HTTPException(status_code=404, detail="Department not found")
    return db_department

@router.delete("/{department_id}")
def delete_department(department_id: int, db: Session = Depends(get_db)):
    db_department = crud.delete_department(db, department_id)
    if not db_department:
        raise HTTPException(status_code=404, detail="Department not found")
    return {"detail": "Department deleted"}
