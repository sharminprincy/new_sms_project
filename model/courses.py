from database import Base
from sqlalchemy import Column,Integer,Float,String,ForeignKey
from sqlalchemy.orm import relationship
import logging  
class Courses(Base):
    __tablename__ = "courses"
    id              = Column(Integer, primary_key=True, autoincrement=True)
    student_id      = Column(Integer, ForeignKey("student.id"), nullable=False)
    english_score   = Column(Float)
    math_score      = Column(Float)
    science_score   = Column(Float)

    student = relationship("Student", back_populates="courses")

logging.debug("hello")

