from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str
students = [
    Student(
        student_id=101,
        name="Arun",
        department="CSE",
        year=3,
        email="arun@gmail.com"
    ),
    Student(
        student_id=102,
        name="Anu",
        department="CSE",
        year=2,
        email="anu@gmail.com"
    ),
    Student(
        student_id=103,
        name="Priya",
        department="IT",
        year=3,
        email="priya@gmail.com"
    )
]
#returing all students
@app.get("/Student")
def get_students():
    return students

#returing particular student
@app.get("/Student/{id}")
def get_student(id: int):
    if id >= 101 and id <= 103:
        return students[id-101]
    else:
        return {"error": "Student not found"}

#udpdating student
@app.put("/Student/{id}")
def update_student(id: int, student: Student):
    if id >= 101 and id <= 103:
        students[id-101] = student
        return {"message": "Student updated successfully"}
    else:
        raise HTTPException(status_code=404, detail="Student not found")

#adding a student
@app.post("/Student")
def add_student(student: Student):
    students.append(student)
    return {
        "message": "Student added successfully",
        "student": student
    }

#deleting a student
@app.delete("/Student/{id}")
def delete_student(id: int):
    for student in students:
        if student.student_id == id:
            students.remove(student)
            return {"message": "Student deleted successfully"}

    raise HTTPException(status_code=404, detail="Student not found")