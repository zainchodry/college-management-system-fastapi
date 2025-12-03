from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class CourseCreate(BaseModel):
    name:str
    description:str

class CourseOut(CourseCreate):
    id:int

    class Config:
        from_attributes = True
