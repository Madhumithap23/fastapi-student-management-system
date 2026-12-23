# Student Management REST API

A beginner-friendly REST API project developed using **Python and FastAPI** to manage student information.

### Features
- GET – Retrieve all students.
- GET by ID – Retrieve a specific student.
- POST – Add a new student.
- PUT – Update student details.
- DELETE – Remove a student.
- Pydantic model for data validation.
- Interactive API documentation using Swagger UI.

### Technologies Used
- Python
- FastAPI
- Pydantic
- Uvicorn

### Run the Project

```bash
pip install fastapi uvicorn
py -m uvicorn main:app --reload
```

### API Documentation

Open `http://127.0.0.1:8000/docs` in your browser.

### Purpose
This project demonstrates the fundamentals of REST API development and CRUD operations using FastAPI.
