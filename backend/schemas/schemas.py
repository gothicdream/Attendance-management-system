from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str

class TokenData(BaseModel):
    username: Optional[str] = None
    role: Optional[str] = None

class EmployeeBase(BaseModel):
    employee_code: str
    name: str
    alias_name: Optional[str] = None
    gender: str
    employee_type: str
    date_of_joining: date
    date_of_confirmation: Optional[date] = None
    official_email: EmailStr
    mobile_no: str
    personal_email: Optional[EmailStr] = None
    status: str = "Active"

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeResponse(EmployeeBase):
    id: int
    user_id: Optional[int] = None

    class Config:
        from_attributes = True

class AttendanceBase(BaseModel):
    date: date
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None
    working_hours: float = 0.0
    attendance_status: str

class AttendanceResponse(AttendanceBase):
    id: int
    employee_id: int

    class Config:
        from_attributes = True

class HolidayCreate(BaseModel):
    date: date
    name: str

class LeaveCreate(BaseModel):
    employee_id: int
    date: date
    type: str
