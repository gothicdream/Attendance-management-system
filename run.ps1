# Start Backend
Start-Process -NoNewWindow -FilePath "uvicorn" -ArgumentList "backend.main:app --reload --port 8000"

# Wait a bit for backend to start
Start-Sleep -Seconds 5

# Start Frontend
streamlit run frontend/app.py
