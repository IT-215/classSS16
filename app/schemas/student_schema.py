from pydantic import BaseModel

class StudentRequestDTO(BaseModel):
    student_name : str
    student_age : int