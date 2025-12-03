from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.students import *
from app.schemas.students import *
from app.models.users import *
from app.models.course import Course
from ..database import get_db

router = APIRouter(
    prefix="/applications",
    tags=["Course Applications"]
)

@router.post("/{student_id}/apply", response_model=CourseApplicationResponse)
def apply_for_course(student_id: int, application: CourseApplicationCreate, db: Session = Depends(get_db)):
    student = db.query(User).filter(User.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student user not found")

    course = db.query(Course).filter(Course.id == application.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    existing_app = db.query(CourseApplication).filter(
        CourseApplication.student_id == student_id,
        CourseApplication.course_id == application.course_id
    ).first()
    
    if existing_app:
        raise HTTPException(status_code=400, detail="You have already applied for this course")

    new_application = CourseApplication(
        student_id=student_id,
        course_id=application.course_id,
        status=StatusChoices.pending
    )
    
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    return new_application

@router.get("/course/{course_id}", response_model=list[CourseApplicationResponse])
def get_course_applications(course_id: int, db: Session = Depends(get_db)):
    apps = db.query(CourseApplication).filter(CourseApplication.course_id == course_id).all()
    return apps

@router.put("/{application_id}/status", response_model=CourseApplicationResponse)
def update_application_status(application_id: int, update_data: CourseApplicationUpdate, db: Session = Depends(get_db)):
    
    application = db.query(CourseApplication).filter(CourseApplication.id == application_id).first()
    
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    application.status = update_data.status
    db.commit()
    db.refresh(application)
    return application