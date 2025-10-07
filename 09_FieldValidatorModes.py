from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    linkedin_url : AnyUrl
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError('Not a valid domain')
        
        return value

    @field_validator('name')
    @classmethod
    def convert_name(cls, value):
        return value.upper()

    # By default mode is after
    @field_validator('age', mode='before') # Now age = '22' will fail since validation is happing before type conversion. Default value of mode is 'after'
    @classmethod
    def check_weight_range(cls, value):
        if 0 < value < 120:
            return value
        raise ValueError("Not a valid age range")


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.allergies)
    print(patient.married)
    print("Inserted successfully")

raw_data = {'name': 'Nikhil', 'age': '22', 'email': 'nikhil@icici.com', 'linkedin_url':'https://linkedin.com/nikhil', 'weight': '75.5', 'married': False, 'allergies': ['Dust'], 'contact_details': { 'phone': '9876543210'}}

patient1 = Patient(**raw_data)
insert_patient_data(patient1)