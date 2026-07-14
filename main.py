from fastapi import FastAPI, Depends, status
from database import Base, engine,  get_db 
from sqlalchemy.orm import Session 
# from sqlalchemy import text
from app.models.student_model import StudentModel
from app.router.student_router import student_router
from app.models.student_model import StudentModel, ProfileModel

app = FastAPI(
    title= "API Student Manager",
    description= "Đây là API quản lý sinh viên",
    version= "1.0.0"
)
Base.metadata.create_all(bind= engine)

app.include_router(student_router)

@app.get("/")
def get_root():
    return {
        "Sever đang chạy bình thường"
        }

