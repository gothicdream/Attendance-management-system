Attendance Management System
A Python app for tracking daily attendance with Streamlit, FastAPI and SQLite.
- Employees check in, check out and review their hours and attendance history.
- Admins import employees from Excel and browse the employee directory. [Sample spreadsheet](sample_employees.xlsx)
Run locally
Use the same Python environment in both terminals. Run these commands from the project root.

Terminal 1 · API
python -m pip install -r requirements.txt email-validator "bcrypt<5"
python -m uvicorn backend.main:app --port 8000
Terminal 2 · Dashboard
python -m streamlit run frontend/app.py --server.address localhost
To create a local admin account, use POST /auth/register-admin in the API docs. Then sign in to the dashboard.
