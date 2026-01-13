from fastapi import FastAPI
from backend.database import engine, Base
from backend.routes import auth, admin, attendance

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Attendance Management System")

app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(attendance.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Attendance System API"}
