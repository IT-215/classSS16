from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
# from app.service.student_service import get_all_student
import app.service.student_service as student_service
from sqlalchemy.exc import SQLAlchemyError
from app.schemas.student_schema import StudentRequestDTO


student_router = APIRouter(
    prefix= "/students",
    tags= ["Students"]
)

# Viết API ngay bên trong router
@student_router.get("/")
def get_all_student(db: Session= Depends(get_db)):
    return {
        "message" : "Lấy dữ liệu thành công",
        "data" : student_service.get_all_student(db)
    }

@student_router.post("/")
def create_team(Student: StudentRequestDTO ,db: Session = Depends(get_db) ):
    Student_data = student_service.add_student(db, Student)
    return {
        "message": "Đã thêm dữ liệu thành công",
        "data": Student_data
    }