# Used to export Pydantic Objects as json or python dictonaries
from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pincode: str

class Patient(BaseModel):
    name: str
    age: int
    address: Address

address_dict = {'city': 'Noida', 'state':'Uttar Pradesh', 'pincode': '000001'}

address1 = Address(**address_dict)

patient_dict = {'name':'Nikhil', 'age': 22, 'address': address1}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump() # Convert to python dictionary
print(temp)
print(type(temp))

print("\n")

temp_json = patient1.model_dump_json() # Convert to json
print(temp_json)
print(type(temp_json)) # Type is str but if we want to export, it can be exported as json

print("\n")

temp_name = patient1.model_dump(include=['name']) # Only name is exported
print(temp_name)
print(type(temp_name))

print("\n")

temp_name_exclude = patient1.model_dump(exclude=['name']) # Only name is excluded
print(temp_name_exclude)
print(type(temp_name_exclude))

print("\n")

# Exclude only state from address
temp_exlude_state = patient1.model_dump(exclude={'address':['state']}) # Only state in address is exluded
print(temp_exlude_state)
print(type(temp_exlude_state))