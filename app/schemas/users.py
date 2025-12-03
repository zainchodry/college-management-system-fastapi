from pydantic import BaseModel, EmailStr, Field
from enum import Enum

class RoleChoices(str, Enum):
    student = "student"
    teacher = "teacher"

class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str
    role:RoleChoices = RoleChoices.student


class UserLogin(BaseModel):
    email:EmailStr
    password:str


class UserOut(BaseModel):
    username:str
    email:EmailStr
    role:RoleChoices

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"
