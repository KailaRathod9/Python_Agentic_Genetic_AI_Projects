from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI() #FastAPI is class/function

@app.get('/welcome')
def get_welocme_msg():
    return{
        "message": "Hello World, FastAPI",
    }


@app.get('/greeting')
def get_greeting():
    return{
        "message": "Good Evening, FastAPI",
    }

class Course(BaseModel):
    course_id: int
    course_name: str
    course_price: float

@app.post('/course')
def add_course(course: Course):
    #logic to insert into db
    return{
        "message": "Course Inserted",
    }