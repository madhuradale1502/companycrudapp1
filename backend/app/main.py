from fastapi import FastAPI
from app.routers import department
from app.database import engine, Base

Base.metadata.create_all(bind=engine)  # Creates tables if not exist

app = FastAPI(title="Company CRUD App")

app.include_router(department.router)
