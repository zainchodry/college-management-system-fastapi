from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.students import *
from app.schemas.students import *
from app.models.users import *
from ..database import get_db

router = APIRouter(
    prefix="/students",
    tags=["Student Profiles"]
)

@router.post("/{user_id}/profile", response_model=StudentProfileOut, status_code=status.HTTP_201_CREATED)
def create_student_profile(user_id: int, profile: StudentProfileCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    existing_profile = db.query(StudentProfile).filter(StudentProfile.user_id == user_id).first()
    if existing_profile:
        raise HTTPException(status_code=400, detail="User already has a profile")

    new_profile = StudentProfile(
        user_id=user_id,
        **profile.dict()
    )
    
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile

@router.get("/{user_id}/profile", response_model=StudentProfileOut)
def get_student_profile(user_id: int, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile
