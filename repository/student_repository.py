from database import sessionLocal
from model.student import Student
from fastapi import status
import logging
logger = logging.getLogger("student_management")
class StudentRepository:
    def __init__(self):
        self.connection = sessionLocal()

    def add_student(self, student: Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.commit()
        self.connection.refresh(student)
        
        logger.info("Database commit successful")
        return student
    

    def get_all_students(self):
           
        return self.connection.query(Student).all()

        
    def get_student_roll(self, student_roll):
        queryStudent = self.connection.query(Student).filter(Student.roll == student_roll).first()
        if not queryStudent :
            raise ValueError("Students not found")
       
        # return {"status": 200, "data": queryStudent,  "message": "Data found"}
        return queryStudent
    
    def get_student_by_email_phone(self, email,roll):
        queryStudent = self.connection.query(Student).filter(Student.email == email or Student.roll == roll).first()
        if queryStudent:
            return queryStudent


    def update_student(self, roll:str, data:dict):
        exitsStudent = self.connection.query(Student).filter(Student.roll == roll).first()
        if exitsStudent is None:
            return

        for key, value in data.items():
            setattr(exitsStudent, key, value)
        self.connection.commit()
        self.connection.refresh(exitsStudent)
        return exitsStudent

    def deleteStudent(self, roll:str):
        existStudent = self.connection.query(Student).filter(Student.roll == roll).first()
        
        if existStudent:
            self.connection.delete(existStudent)
            self.connection.commit()
        
        return existStudent
        



