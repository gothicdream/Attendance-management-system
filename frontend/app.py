import streamlit as st
from frontend.auth_ui import login, logout
from frontend.admin_ui import admin_dashboard
from frontend.employee_ui import employee_dashboard

st.set_page_config(page_title="Attendance System", layout="wide")

def main():
    if "token" not in st.session_state:
        login()
    else:
        logout()
        role = st.session_state.get("role", "employee")
        
        if role == "admin":
            admin_dashboard()
        else:
            employee_dashboard()

if __name__ == "__main__":
    main()
