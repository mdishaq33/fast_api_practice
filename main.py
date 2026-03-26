from fastapi import FastAPI
from pydantic import BaseModel  

app= FastAPI()

#fake data for doctors
doctors= [
    {"id": 1, "name": "Dr. Smith", "specialty": "Cardiology"},
    {"id": 2, "name": "Dr. Johnson", "specialty": "Neurology"},
    {"id": 3, "name": "Dr. Lee", "specialty": "Pediatrics"} 
]


# 1. Get all doctors
@app.get("/doctors")
def get_doctors():
    return doctors

# 2. Get doctors by id

@app.get("/doctor/{doctor_id}")
def get_doctor(doctor_id:int):
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            return doctor
    return {"message": "Doctor not found"}  


#3. Pydantic Model
class Doctor(BaseModel):
    id: int
    name: str
    specialty: str

#post api
@app.post("/doctors")
def add_doctor(doctor: Doctor):
    doctors.append(doctor.dict())
    return {"message": "Doctor added successfully", "doctor": doctor}