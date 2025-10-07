from pydantic import BaseModel
from typing import List, Dict, Optional

class Patient(BaseModel):
    name: str
    age: int
    weight: float
    married: bool = False # This is not required field (Not 'Optional'). Optional can be None.
    allergies: Optional[List[str]] = None # Wrap in Optional. Needs default value None
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies) # Printing allergies
    print(patient.married)
    print("Inserted successfully")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Updated successfully")

# Remove allergies as it's optional also remove married (has default value set)
raw_data = {'name': 'Nikhil', 'age': 22, 'weight': 75.5, 'contact_details': {'email': 'nikhil@gmail.com', 'phone': '9876543210'}}

patient1 = Patient(**raw_data)
insert_patient_data(patient1)