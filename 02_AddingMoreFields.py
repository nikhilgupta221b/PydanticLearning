from pydantic import BaseModel
from typing import List, Dict

class Patient(BaseModel):
    name: str
    age: int
    weight: float
    married: bool
    allergies: List[str] # can't use list directly we have to validate each item in list as well.
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted successfully")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Updated successfully")

raw_data = {'name': 'Nikhil', 'age': 22, 'weight': 75.5, 'married': True, 'allergies': ['Pollen', 'Dust'], 'contact_details': {'email': 'nikhil@gmail.com', 'phone': '9876543210'}}

patient1 = Patient(**raw_data)
insert_patient_data(patient1)

update_patient_data(patient1)