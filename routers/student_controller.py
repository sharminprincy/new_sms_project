from fastapi import APIRouter, status, HTTPException
from schema import StudentResponse,StudentCreate, StudentUpdate
from service.student_service import StudentService
import logging
import traceback
router =  APIRouter(prefix="/students",tags=["Student"])
logger = logging.getLogger("student_management")

@router.post("/student", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(student_create: StudentCreate):
    service = StudentService()
    logger.info("Student creation request received")
    try:
        logger.debug(
            "Student data received: %s",
            student_create.model_dump()
        )
        result = service.add_student(student_create)
        logger.debug("Service result: %s", result)
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail = str(e)
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Internal Servre Error"
        )

@router.get("/student-list", response_model=list[StudentResponse], status_code=status.HTTP_200_OK)
def get_student_all():
    service = StudentService()
    try:
        result = service.get_all_student()
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail = str(e)
        )

@router.get("/student/{roll}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
def get_student(roll: str):
    service = StudentService()
    try:
        result = service.get_student_roll(roll)
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.patch("/student/{roll}", status_code=status.HTTP_200_OK)
def update_student(roll:str, student_update:StudentUpdate):
    service = StudentService()
    
    try:
        result = service.update_student(roll, student_update)
        return result
    except ValueError as e:
        raise HTTPException(
            detail=str(e),
            status_code=status.HTTP_400_BAD_REQUEST
        )

@router.delete("/student/{roll}", status_code=status.HTTP_200_OK)
def delete_student(roll:str):
    service = StudentService()
    try:
        student = service.delete_student(roll)
        return {
            "message": "Student deleted successfully",
            "student": student
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )



