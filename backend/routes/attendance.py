from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, date
from backend.database import get_db
from backend.auth.dependencies import get_current_user
from backend.models.models import User, Attendance, Employee
from backend.services.logic import determine_status, calculate_working_hours
from backend.schemas.schemas import AttendanceResponse

router = APIRouter(prefix="/attendance", tags=["Attendance"])

@router.post("/check-in")
def check_in(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not current_user.employee:
        raise HTTPException(status_code=400, detail="User is not linked to an employee profile")
    
    today = date.today()
    attendance = db.query(Attendance).filter(Attendance.employee_id == current_user.employee.id, Attendance.date == today).first()
    
    if attendance and attendance.check_in:
        raise HTTPException(status_code=400, detail="Already checked in today")
    
    if not attendance:
        attendance = Attendance(employee_id=current_user.employee.id, date=today)
    
    attendance.check_in = datetime.now()
    attendance.attendance_status = "PRESENT" # Initial status
    
    db.add(attendance)
    db.commit()
    return {"msg": "Checked in successfully", "time": attendance.check_in}

@router.post("/check-out")
def check_out(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not current_user.employee:
        raise HTTPException(status_code=400, detail="User is not linked to an employee profile")
    
    today = date.today()
    attendance = db.query(Attendance).filter(Attendance.employee_id == current_user.employee.id, Attendance.date == today).first()
    
    if not attendance or not attendance.check_in:
        raise HTTPException(status_code=400, detail="No check-in record found for today")
    
    attendance.check_out = datetime.now()
    attendance.working_hours = calculate_working_hours(attendance.check_in, attendance.check_out)
    attendance.attendance_status = determine_status(current_user.employee, today, attendance.check_in, attendance.check_out, db)
    
    db.commit()
    return {"msg": "Checked out successfully", "time": attendance.check_out, "hours": attendance.working_hours, "status": attendance.attendance_status}

@router.get("/me", response_model=list[AttendanceResponse])
def get_my_attendance(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not current_user.employee:
        return []
    return db.query(Attendance).filter(Attendance.employee_id == current_user.employee.id).order_by(Attendance.date.desc()).all()

@router.get("/report")
def get_report(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Admin can see all, Employee sees own? The requirement says Admin views reports.
    if current_user.role == "admin":
        return db.query(Attendance).all()
    else:
        # Fallback for employee
        return get_my_attendance(db, current_user)
