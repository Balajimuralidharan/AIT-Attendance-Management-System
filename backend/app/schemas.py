
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class StudentCreate(BaseModel):
    roll_number: str = Field(min_length=2, max_length=30)
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    department: str = Field(min_length=2, max_length=100)
    course_title: str = Field(min_length=2, max_length=150)


class StudentUpdate(StudentCreate):
    pass


class StudentRead(BaseModel):
    id: int
    roll_number: str
    full_name: str
    email: EmailStr
    department: str
    course_title: str = ""
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
