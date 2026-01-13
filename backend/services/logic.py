from datetime import datetime, date, timedelta
from sqlalchemy.orm import Session
from backend.models.models import Attendance, Employee, Holiday, Leave, AttendanceStatus

def calculate_working_hours(check_in: datetime, check_out: datetime) -> float:
    if not check_in or not check_out:
        return 0.0
    diff = check_out - check_in
    return round(diff.total_seconds() / 3600, 2)

def determine_status(employee: Employee, attendance_date: date, check_in: datetime, check_out: datetime, db: Session) -> str:
    # 1. Check if Terminated/Resigned
    if employee.status in ["Terminated", "Resigned"]:
        return employee.status.upper()

    # 2. Check Holiday
    holiday = db.query(Holiday).filter(Holiday.date == attendance_date).first()
    if holiday:
        return AttendanceStatus.HOLIDAY

    # 3. Check Leave
    leave = db.query(Leave).filter(Leave.employee_id == employee.id, Leave.date == attendance_date).first()
    if leave:
        return AttendanceStatus.LEAVE

    # 4. Check Attendance Logic
    if not check_in:
        return AttendanceStatus.ABSENT
    
    if not check_out:
        # Still working or forgot to check out? 
        # For calculation purposes, if day is over and no checkout, it might be ABSENT or UNSCHEDULED depending on policy.
        # Here we will return UNSCHEDULED if checked in but not out yet (real-time)
        return AttendanceStatus.UNSCHEDULED

    hours = calculate_working_hours(check_in, check_out)
    
    if hours >= 7:
        return AttendanceStatus.PRESENT
    elif 0 < hours < 7:
        return AttendanceStatus.UNSCHEDULED
    else:
        return AttendanceStatus.ABSENT
