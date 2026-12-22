from fastapi import FastAPI
from pymongo import MongoClient
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    email: int
    course: str

class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None

app = FastAPI()

client = MongoClient("mongodb://localhost:27017/")

# Select Database
db = client["student_db"]

# Select Collection
students_collection = db["students"]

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
