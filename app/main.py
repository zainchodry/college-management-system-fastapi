from fastapi import FastAPI
from .database import engine, Base
from app.routes import users, student, course, application

# Create Database Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="College Management System")

# Include the routers (registering the routes)
app.include_router(users.router)
app.include_router(student.router)
app.include_router(course.router)
app.include_router(application.router)

@app.get("/")
def root():
    return {"message": "Welcome to the College Management System API"}