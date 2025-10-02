from sqlalchemy.orm import Session
from app import models, schemas

def get_departments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Department).offset(skip).limit(limit).all()

def get_department(db: Session, department_id: int):
    return db.query(models.Department).filter(models.Department.id == department_id).first()

def create_department(db: Session, department: schemas.DepartmentCreate):
    db_department = models.Department(name=department.name, location=department.location)
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department

def update_department(db: Session, department_id: int, updates: schemas.DepartmentUpdate):
    db_department = db.query(models.Department).filter(models.Department.id == department_id).first()
    if db_department:
        db_department.name = updates.name
        db_department.location = updates.location
        db.commit()
        db.refresh(db_department)
    return db_department

def delete_department(db: Session, department_id: int):
    db_department = db.query(models.Department).filter(models.Department.id == department_id).first()
    if db_department:
        db.delete(db_department)
        db.commit()
    return db_department
