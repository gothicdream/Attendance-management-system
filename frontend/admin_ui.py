import streamlit as st
import requests
import pandas as pd
from frontend.auth_ui import API_URL

def admin_dashboard():
    st.title("Admin Dashboard")
    
    headers = {"Authorization": f"Bearer {st.session_state['token']}"}
    
    tab1, tab2, tab3 = st.tabs(["Import Employees", "View Employees", "Reports"])
    
    with tab1:
        st.header("Import Employees from Excel")
        uploaded_file = st.file_uploader("Choose an Excel file", type=["xls", "xlsx"])
        
        if uploaded_file is not None:
            if st.button("Upload"):
                files = {"file": (uploaded_file.name, uploaded_file, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")}
                try:
                    res = requests.post(f"{API_URL}/admin/import-employees", headers=headers, files=files)
                    if res.status_code == 200:
                        st.success(res.json()["msg"])
                    else:
                        st.error(f"Error: {res.text}")
                except Exception as e:
                    st.error(f"Request failed: {e}")

    with tab2:
        st.header("Employee List")
        if st.button("Refresh List"):
            try:
                res = requests.get(f"{API_URL}/admin/employees", headers=headers)
                if res.status_code == 200:
                    employees = res.json()
                    if employees:
                        df = pd.DataFrame(employees)
                        st.dataframe(df)
                    else:
                        st.info("No employees found.")
                else:
                    st.error("Failed to fetch employees")
            except Exception as e:
                st.error(f"Error: {e}")

    with tab3:
        st.header("Attendance Reports")
        # Placeholder for reports
        st.info("Reporting feature coming soon.")
