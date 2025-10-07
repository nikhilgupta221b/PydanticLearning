from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    # name: str = Field(max_length=50)
    # Annotated used to add metadata using Field
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nikhil', 'Aryan'])]
    age: int = Field(gt=0, lt=120)
    email: EmailStr
    linkedin_url : AnyUrl
    weight: float = Field(gt=0)
    # married: bool = False
    # Default value is also defined using Field now
    married: Annotated[bool, Field(default=False, description='Is the patient married?')]
    allergies: Optional[List[str]] = Field(default=None, max_length=5)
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