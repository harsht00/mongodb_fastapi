from fastapi import FastAPI
from pymongo import MongoClient
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    email: str
    course: str

class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None

def format_student(student):

    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "email": student["email"],
        "course": student["course"]
    }

app = FastAPI()

client = MongoClient("mongodb://localhost:27017/")

# Select Database
db = client["student_db"]

# Select Collection
students_collection = db["students"]

@app.post("/students")
def create_student(student: Student):
    student_data = student.model_dump()
    result = students_collection.insert_one(student_data)
    return{
        "message": "Student created successfully",
        "student_id": str(result.inserted_id)
    }

@app.get("/health")
def health_check():
    return{
        "message": "API is working fine",
    }

@app.get("/db-check")
def database_check():
    try:
        client.admin.command("ping")

        return{
            "message": "MongoDB connected successfully",
        }
    except Exception as e:
        return{
            "message": "MongoDB connection failed",
            "error": str(e)
        }

@app.get("/find_students")
def get_students():
    students = students_collection.find()
    result = []
    for student in students:
        result.append(format_student(student))
    return result