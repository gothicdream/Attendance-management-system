import pandas as pd
from datetime import date

data = {
    "Employee Code": ["E001", "E002", "E003"],
    "Name": ["John Doe", "Jane Smith", "Alice Johnson"],
    "Alias Name": ["Johnny", "Janey", "Ali"],
    "Gender": ["Male", "Female", "Female"],
    "Employee Type": ["Full-time", "Contract", "Full-time"],
    "Date of Joining": [date(2023, 1, 15), date(2023, 3, 1), date(2023, 6, 10)],
    "Official Mail": ["john@example.com", "jane@example.com", "alice@example.com"],
    "Mobile Number": ["1234567890", "0987654321", "1122334455"],
    "Personal Mail": ["john.doe@gmail.com", "jane.smith@gmail.com", "alice.j@gmail.com"]
}

df = pd.DataFrame(data)
df.to_excel("sample_employees.xlsx", index=False)
print("Created sample_employees.xlsx")
