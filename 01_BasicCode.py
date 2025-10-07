from pydantic import BaseModel

# Define a data model
class Patient(BaseModel):
    name: str
    age: int

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted successfully")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Updated successfully")

# '30' will be auto converted to int 30
raw_data = {"name":"Nikhil", "age": '30'}

# Create an object from Pydantic Model
patient1 = Patient(**raw_data)
insert_patient_data(patient1)

update_patient_data(patient1)