import streamlit as st
import requests
import pandas as pd
from frontend.auth_ui import API_URL

def employee_dashboard():
    st.title("Employee Dashboard")
    
    headers = {"Authorization": f"Bearer {st.session_state['token']}"}
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Check In", use_container_width=True):
            try:
                res = requests.post(f"{API_URL}/attendance/check-in", headers=headers)
                if res.status_code == 200:
                    st.success(f"Checked in at {res.json()['time']}")
                else:
                    st.error(res.json().get("detail", "Error checking in"))
            except Exception as e:
                st.error(f"Error: {e}")
                
    with col2:
        if st.button("Check Out", use_container_width=True):
            try:
                res = requests.post(f"{API_URL}/attendance/check-out", headers=headers)
                if res.status_code == 200:
                    data = res.json()
                    st.success(f"Checked out at {data['time']}")
                    st.info(f"Working Hours: {data['hours']} | Status: {data['status']}")
                else:
                    st.error(res.json().get("detail", "Error checking out"))
            except Exception as e:
                st.error(f"Error: {e}")

    st.divider()
    st.subheader("My Attendance History")
    
    try:
        res = requests.get(f"{API_URL}/attendance/me", headers=headers)
        if res.status_code == 200:
            records = res.json()
            if records:
                df = pd.DataFrame(records)
                st.dataframe(df)
            else:
                st.info("No attendance records found.")
        else:
            st.error("Failed to fetch history")
    except Exception as e:
        st.error(f"Error: {e}")
