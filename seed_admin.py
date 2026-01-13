import requests

API_URL = "http://localhost:8000"

def create_admin():
    print("Creating admin user...")
    try:
        response = requests.post(
            f"{API_URL}/auth/register-admin",
            json={"username": "admin", "password": "adminpassword"}
        )
        if response.status_code == 200:
            print("Success: Admin user created.")
            print("Username: admin")
            print("Password: adminpassword")
        elif response.status_code == 400:
            print("Info: Admin user likely already exists.")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Failed to connect to backend: {e}")
        print("Make sure the backend is running on port 8000!")

if __name__ == "__main__":
    create_admin()
