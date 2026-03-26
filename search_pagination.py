from typing import Optional
from fastapi import FastAPI

app = FastAPI()

# Fake database
doctors = [
    {"id": 1, "name": "Dr A", "specialization": "Cardiology"},
    {"id": 2, "name": "Dr B", "specialization": "Dentist"},
    {"id": 3, "name": "Dr C", "specialization": "Cardiology"},
    {"id": 4, "name": "Dr D", "specialization": "Neurology"},
]

@app.get("/doctors")
def get_doctors(
    specialization: Optional[str] = None,
    sort_by: Optional[str] = None,
    skip: int = 0,
    limit: int = 5
):
    result = doctors

    # 🔍 SEARCH
    if specialization:
        result = [d for d in result if d["specialization"] == specialization]

    # 🔽 SORTING
    if sort_by == "name":
        result = sorted(result, key=lambda x: x["name"])
    elif sort_by == "id":
        result = sorted(result, key=lambda x: x["id"])

    # 📄 PAGINATION
    return result[skip: skip + limit]