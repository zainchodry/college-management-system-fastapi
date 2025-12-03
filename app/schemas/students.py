from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class StatusChoices(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"



class StudentProfileCreate(BaseModel):
    full_name: str
    father_name: str
    age: int
    address: Optional[str] = None
    phone: str


class StudentProfileOut(StudentProfileCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True


class CourseApplicationCreate(BaseModel):
    course_id: int

class CourseApplicationUpdate(BaseModel):
    status: StatusChoices

class CourseApplicationResponse(CourseApplicationCreate):
    id: int
    student_id: int
    status: StatusChoices
    applied_date: datetime

    class Config:
        from_attributes = True
