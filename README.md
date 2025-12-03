College Management System API

A robust RESTful API built with FastAPI and SQLAlchemy to manage university operations. This system handles user roles (Students/Teachers), student profiles, course management, and the course application process.

🚀 Features

User Management: Registration for Students and Teachers with unique email/username enforcement.

Role-Based Logic: Distinguishes between Student and Teacher capabilities.

Student Profiles: Enforces a strict One-to-One relationship between a User and their Student Profile.

Course Management: Create and list available college courses.

Application System:

Students can apply for courses.

Prevents duplicate applications for the same course.

Teachers can review, approve, or reject applications.

Database: Relational database structure using SQLAlchemy with Foreign Keys and Constraints.

🛠️ Tech Stack

Language: Python 3.9+

Framework: FastAPI

Database ORM: SQLAlchemy

Data Validation: Pydantic

Server: Uvicorn

📂 Project Structure

├── app
│   ├── __init__.py
│   ├── main.py              # Entry point, initializes app and routes
│   ├── database.py          # DB connection and SessionLocal
│   ├── models               # Database Tables
│   │   ├── users.py
│   │   ├── students.py
│   │   └── course.py
│   ├── schemas.py           # Pydantic Models (Request/Response bodies)
│   └── routers              # API Routes
│       ├── users.py
│       ├── students.py
│       ├── courses.py
│       └── applications.py
├── requirements.txt         # Project dependencies
└── README.md                # Documentation


⚙️ Installation & Setup

1. Clone the Repository

git clone [https://github.com/zainchodrye/college-management-system-fastapi.git](https://github.com/zainchodry/college-management-system-fastapi.git)
cd college-management-system-fastapi


2. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate


3. Install Dependencies

pip install fastapi uvicorn sqlalchemy pydantic
# If using a specific DB adapter like Postgres, install psycopg2 as well


4. Run the Server

The application uses Uvicorn as the ASGI server.

uvicorn app.main:app --reload


The API will be available at http://127.0.0.1:8000.

5. Access Interactive Documentation

FastAPI provides automatic documentation. Once the server is running, visit:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

🔗 API Endpoints

👤 Users

Method

Endpoint

Description

POST

/users/

Register a new user (Student or Teacher)

GET

/users/{user_id}

Get user details by ID

🎓 Student Profiles

Method

Endpoint

Description

POST

/students/{user_id}/profile

Create a profile for a registered user

GET

/students/{user_id}/profile

Get profile details

📚 Courses

Method

Endpoint

Description

POST

/courses/

Create a new course

GET

/courses/

List all available courses

GET

/courses/{course_id}

Get specific course details

📝 Applications

Method

Endpoint

Description

POST

/applications/{student_id}/apply

Student applies for a course

GET

/applications/course/{course_id}

View all applications for a specific course

PUT

/applications/{app_id}/status

Update status (Approve/Reject)

🧪 Testing Data (JSON Examples)

Use these JSON bodies to test the API in Postman or Thunder Client.

1. Create a Teacher

POST /users/

{
  "username": "prof_smith",
  "email": "smith@college.com",
  "password": "securepass",
  "role": "teacher"
}


2. Create a Student

POST /users/

{
  "username": "john_doe",
  "email": "john@student.com",
  "password": "studentpass",
  "role": "student"
}


3. Create Student Profile

POST /students/{user_id}/profile  (Replace {user_id} with actual ID)

{
  "full_name": "John Doe",
  "father_name": "Robert Doe",
  "age": 20,
  "address": "123 Campus Dr",
  "phone": "555-0199"
}


4. Create a Course

POST /courses/

{
  "name": "Intro to Python",
  "description": "Learn the basics of Python programming."
}


5. Apply for Course

POST /applications/{student_id}/apply

{
  "course_id": 1
}


6. Approve Application

PUT /applications/{application_id}/status

{
  "status": "approved"
}


🗺️ Database Schema Relationships

User ↔ StudentProfile: One-to-One. (A user can only have one profile).

User ↔ CourseApplication: One-to-Many. (A student can apply to multiple courses).

Course ↔ CourseApplication: One-to-Many. (A course can have multiple student applications).�

🔮 Future Improvements

JWT Authentication: Replace string passwords with hashed passwords and JWT tokens for secure login.

Pagination: Add