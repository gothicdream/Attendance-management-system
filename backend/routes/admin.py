from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.auth.dependencies import get_current_admin
from backend.models.models import Employee, User
from backend.schemas.schemas import EmployeeResponse
from backend.auth.jwt_handler import get_password_hash
import pandas as pd
import io

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/import-employees")
async def import_employees(file: UploadFile = File(...), db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    if not file.filename.endswith(('.xls', '.xlsx')):
        raise HTTPException(status_code=400, detail="Invalid file format. Please upload Excel file.")
    
    content = await file.read()
    try:
        df = pd.read_excel(io.BytesIO(content))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error reading Excel file: {str(e)}")

    # Expected columns: Name, Employee Code, Alias Name, Gender, Employee Type, Date of Joining, Official Mail, Mobile Number
    # We will create a User for each employee with default password (e.g., employee_code)
    
    count = 0
    for index, row in df.iterrows():
        try:
            emp_code = str(row['Employee Code'])
            email = row['Official Mail']
            
            # Check if exists
            if db.query(Employee).filter(Employee.employee_code == emp_code).first():
                continue

            # Create User
            hashed_pwd = get_password_hash(emp_code) # Default password is employee code
            new_user = User(username=email, password_hash=hashed_pwd, role="employee")
            db.add(new_user)
            db.flush() # to get user id

            # Create Employee
            new_emp = Employee(
                user_id=new_user.id,
                employee_code=emp_code,
                name=row['Name'],
                alias_name=row.get('Alias Name'),
                gender=row['Gender'],
                employee_type=row['Employee Type'],
                date_of_joining=pd.to_datetime(row['Date of Joining']).date(),
                official_email=email,
                mobile_no=str(row['Mobile Number']),
                personal_email=row.get('Personal Mail'),
                status="Active"
            )
            db.add(new_emp)
            count += 1
        except Exception as e:
            print(f"Skipping row {index}: {e}")
            continue
            
    db.commit()
    return {"msg": f"Successfully imported {count} employees"}

@router.get("/employees", response_model=list[EmployeeResponse])
def get_employees(db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    return db.query(Employee).all()
