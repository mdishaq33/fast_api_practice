from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Fake DB
doctors = []

# Model
class Doctor(BaseModel):
    id: int
    name: str
    specialization: str

# ----------------------
# CREATE (POST)
# ----------------------
@app.post("/doctors")
def add_doctor(doctor: Doctor):
    doctors.append(doctor.dict())
    return {"message": "Doctor added", "data": doctor}

# ----------------------
# READ (GET)
# ----------------------
@app.get("/doctors")
def get_doctors():
    return doctors

# ----------------------
# UPDATE (PUT)
# ----------------------
@app.put("/doctors/{doctor_id}")
def update_doctor(doctor_id: int, updated: Doctor):
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            doctor.update(updated.dict())
            return {"message": "Doctor updated", "data": doctor}

    raise HTTPException(status_code=404, detail="Doctor not found")

# ----------------------
# DELETE (DELETE)
@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: int):
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            doctors.remove(doctor)
            return {"message": "Doctor deleted"}

    raise HTTPException(status_code=404, detail="Doctor not found")