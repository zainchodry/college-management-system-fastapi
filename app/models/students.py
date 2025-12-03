from app.database import Base
from sqlalchemy import Column, String, Integer, ForeignKey, Text, Enum, DateTime
from sqlalchemy.orm import relationship
import enum
from datetime import datetime

class StatusChoices(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class StudentProfile(Base):
    __tablename__ = "student_profiles" # Snake_case is standard for DB tables

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    
    full_name = Column(String, nullable=False)
    father_name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    address = Column(Text, nullable=True)
    phone = Column(String, nullable=False)

    user = relationship("User", back_populates="profile")


class CourseApplication(Base):
    __tablename__= "course_applications"

    id = Column(Integer, primary_key=True, index=True)
    
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    
    status = Column(Enum(StatusChoices), default=StatusChoices.pending)
    applied_date = Column(DateTime, default=datetime.now)

    student_user = relationship("User", back_populates="applications")
    course = relationship("Course", back_populates="applications")