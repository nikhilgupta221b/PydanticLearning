from pydantic import BaseModel, EmailStr, AnyUrl # uv add 'pydantic[email]'
from typing import List, Dict, Optional

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr # From Pydantic
    linkedin_url : AnyUrl # From Pydantic
    weight: float
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.allergies)
    print(patient.married)
    print("Inserted successfully")

raw_data = {'name': 'Nikhil', 'age': 22, 'email': 'nikhil@gmail.com', 'linkedin_url':'https://linkedin.com/nikhil', 'weight': 75.5, 'contact_details': { 'phone': '9876543210'}}

patient1 = Patient(**raw_data)
insert_patient_data(patient1)