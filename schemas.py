from pydantic import BaseModel

# ======================
# Department Schemas
# ======================
class DepartmentCreate(BaseModel):
    name: str

class DepartmentResponse(DepartmentCreate):
    id: int

    class Config:
        orm_mode = True


# ======================
# Student Schemas
# ======================
class StudentCreate(BaseModel):
    name: str
    age: int
    department_id: int

class StudentResponse(StudentCreate):
    id: int

    class Config:
        orm_mode = True


# ======================
# Teacher Schemas
# ======================
class TeacherCreate(BaseModel):
    name: str
    subject: str
    department_id: int

class TeacherResponse(TeacherCreate):
    id: int

    class Config:
        orm_mode = True