from fastapi import FastAPI
from model import student,courses
from database import Base,engine
from routers.student_controller import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management")
app.include_router(router)                  # Registry the router to main

@router.get("/")
def home():
    return {"message": "Student Management API is running"}
