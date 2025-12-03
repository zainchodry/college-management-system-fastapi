from app.database import Base
from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.orm import relationship
import enum

class RoleChoices(str, enum.Enum):
    student = "student"
    teacher = "teacher"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False) # Must be unique
    email = Column(String, unique=True, index=True, nullable=False) # Unique and Indexed for fast login
    password = Column(String, nullable=False)
    role = Column(Enum(RoleChoices), default=RoleChoices.student)

    profile = relationship("StudentProfile", back_populates="user", uselist=False)
    applications = relationship("CourseApplication", back_populates="student_user")