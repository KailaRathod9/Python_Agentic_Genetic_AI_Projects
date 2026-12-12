from fastapi import FastAPI
from pydantic import BaseModel

from db import (
    create_table,
    create_student,
    get_students,
    get_student_by_id,
    update_student,
    delete_student_by_id
)

app = FastAPI()


class Student(BaseModel):
    name: str
    course: str
    fee: float


@app.on_event("startup")
def startup():
    create_table()


@app.get("/")
def home():
    return {
        "message": "Student API is running"
    }


@app.post("/students")
def add_student(student: Student):
    return create_student(student)


@app.get("/students")
def get_all_students():
    return get_students()


@app.get("/students/{student_id}")
def get_student(student_id: int):
    return get_student_by_id(student_id)


@app.put("/students/{student_id}")
def update_student_api(student_id: int, student: Student):
    return update_student(student_id, student)


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    return delete_student_by_id(student_id)