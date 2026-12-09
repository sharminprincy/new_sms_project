from database import sessionLocal
from repository.student_repository import StudentRepository
from schema import StudentCreate,StudentUpdate, StudentResponse
from model.student import Student
import logging
logger = logging.getLogger("student_management")

class StudentService:
    def __init__(self):
        self.repository = StudentRepository()

    def add_student(self, student_create: StudentCreate):

        #Check existing Data with email
        exitsStudent = self.repository.get_student_by_email_phone(student_create.email,student_create.roll)
        logger.debug(
                    "Student data received: %s",
                    exitsStudent
                )
        if exitsStudent:
            raise ValueError("Student with email or roll aleady exits")

        # Save through Repository
        model = Student(**student_create.model_dump())
        logger.debug(
            "Student data received: %s",
            model
        )
        result = self.repository.add_student(model)
        return result

    def get_all_student(self):
        result = self.repository.get_all_students()
        return result

    def update_student(self, roll:str, student_update:StudentUpdate):
        data = student_update.model_dump(exclude_unset=True, exclude_none=True)
        db_object = self.repository.update_student(roll, data)
        return StudentResponse.model_validate(db_object)

    def get_student_roll(self, roll:str):
        result = self.repository.get_student_roll(roll)
        return result

    def delete_student(self, roll:str):
        student = self.repository.deleteStudent(roll)

        if not student:
            raise ValueError("Student Not Found")
        
        return student

    

    


