from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey, DateTime, Float, Enum
from sqlalchemy.orm import relationship
from backend.database import Base
import enum
from datetime import datetime

class Role(str, enum.Enum):
    admin = "admin"
    employee = "employee"

class AttendanceStatus(str, enum.Enum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"
    LEAVE = "LEAVE"
    HOLIDAY = "HOLIDAY"
    TERMINATED = "TERMINATED"
    RESIGNED = "RESIGNED"
    UNSCHEDULED = "UNSCHEDULED"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String, default="employee") # stored as string for simplicity, validated by enum in schema
    is_active = Column(Boolean, default=True)

    employee = relationship("Employee", back_populates="user", uselist=False)

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True) # Link to login user
    employee_code = Column(String, unique=True, index=True)
    name = Column(String)
    alias_name = Column(String, nullable=True)
    gender = Column(String)
    employee_type = Column(String) # e.g. Full-time, Contract
    date_of_joining = Column(Date)
    date_of_confirmation = Column(Date, nullable=True)
    official_email = Column(String, unique=True, index=True)
    mobile_no = Column(String)
    personal_email = Column(String, nullable=True)
    status = Column(String, default="Active") # Active, Terminated, Resigned

    user = relationship("User", back_populates="employee")
    attendance_records = relationship("Attendance", back_populates="employee")
    leaves = relationship("Leave", back_populates="employee")

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    date = Column(Date, index=True)
    check_in = Column(DateTime, nullable=True)
    check_out = Column(DateTime, nullable=True)
    working_hours = Column(Float, default=0.0)
    attendance_status = Column(String) # Enum value

    employee = relationship("Employee", back_populates="attendance_records")

class Holiday(Base):
    __tablename__ = "holidays"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, unique=True)
    name = Column(String)

class Leave(Base):
    __tablename__ = "leaves"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    date = Column(Date)
    type = Column(String) # Sick, Casual, etc.
    
    employee = relationship("Employee", back_populates="leaves")
