from pydantic import BaseModel, EmailStr, AnyUrl, computed_field
from typing import List, Dict

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    linkedin_url : AnyUrl
    weight: float # kgs
    height: float # meters
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @computed_field
    @property
    def bmi(self) -> float: # Name of the function becomes name of the field
        bmi = round(self.weight/(self.height**2), 2)
        return bmi

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.height)
    print('BMI ', patient.bmi) # Printing BMI
    print("Inserted successfully")

raw_data = {'name': 'Nikhil', 'age': '65', 'email': 'nikhil@icici.com', 'linkedin_url':'https://linkedin.com/nikhil', 'weight': 75.5, 'height': 1.75, 'married': False, 'allergies': ['Dust'], 'contact_details': { 'phone': '9876543210', 'emergency': '9878987890'}}

patient1 = Patient(**raw_data)
insert_patient_data(patient1)