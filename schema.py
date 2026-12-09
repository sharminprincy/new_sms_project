from pydantic import BaseModel, ConfigDict
from typing import Optional


class StudentCreate(BaseModel):
    name: str
    roll: str
    session: str
    email: str
    email: str
    phone: str
    address: str
    department: str

class StudentResponse(StudentCreate):       #Inherit StudentCreate
    id: int

    model_config = ConfigDict(from_attributes=True)

class StudentUpdate(BaseModel):
    name: Optional[str]         = None
    roll: Optional[str]         = None
    session: Optional[str]      = None
    email: Optional[str]        = None
    email: Optional[str]        = None
    phone: Optional[str]        = None
    address: Optional[str]      = None
    department: Optional[str]   = None