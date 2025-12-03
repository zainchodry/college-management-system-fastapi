from app.database import Base
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True) # Course names should usually be unique
    description = Column(Text, nullable=False)

    applications = relationship("CourseApplication", back_populates="course")