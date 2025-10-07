from pydantic import BaseModel, EmailStr, AnyUrl, model_validator
from typing import List, Dict

# If age is greater than 60 then in contact_details there should be an emergency number. 
# This can't be done with field_validator as this is useful for only one field.
class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    linkedin_url : AnyUrl
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patient older than 60 should have an emergency contact.')
    

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.allergies)
    print(patient.married)
    print("Inserted successfully")

raw_data = {'name': 'Nikhil', 'age': '65', 'email': 'nikhil@icici.com', 'linkedin_url':'https://linkedin.com/nikhil', 'weight': '75.5', 'married': False, 'allergies': ['Dust'], 'contact_details': { 'phone': '9876543210', 'emergency': '9878987890'}} # Passing Emergency for older patients

patient1 = Patient(**raw_data)
insert_patient_data(patient1)