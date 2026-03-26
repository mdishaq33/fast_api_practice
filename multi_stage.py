from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Fake DB
doctors = []
appointments = []

# Models
class Doctor(BaseModel):
    id: int
    name: str
    specialization: str

class Appointment(BaseModel):
    id: int
    patient_name: str
    doctor_id: int
    time: str

# ----------------------
# Add doctor
# ----------------------
@app.post("/doctors")
def add_doctor(doctor: Doctor):
    doctors.append(doctor.dict())
    return {"message": "Doctor added"}

# ----------------------
# Book appointment (WORKFLOW 🔥)
# ----------------------
@app.post("/appointments")
def book_appointment(data: Appointment):

    # STEP 1: Check doctor exists
    doctor_exists = False
    for doctor in doctors:
        if doctor["id"] == data.doctor_id:
            doctor_exists = True

    if not doctor_exists:
        raise HTTPException(status_code=404, detail="Doctor not found")

    # STEP 2: Check slot available
    for appt in appointments:
        if appt["doctor_id"] == data.doctor_id and appt["time"] == data.time:
            raise HTTPException(status_code=400, detail="Slot already booked")

    # STEP 3: Save appointment
    appointments.append(data.dict())

    # STEP 4: Return success
    return {"message": "Appointment booked", "data": data}


# ----------------------
# Get appointments
# ----------------------
@app.get("/appointments")
def get_appointments():
    return appointments