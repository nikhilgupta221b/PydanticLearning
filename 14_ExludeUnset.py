# Used to export Pydantic Objects as json or python dictonaries
from pydantic import BaseModel

class Address(BaseModel):
    city: str = 'Lucknow' # Default value of city
    state: str
    pincode: str

class Patient(BaseModel):
    name: str
    age: int = 50 # Default value of age
    address: Address

address_dict = {'state':'Uttar Pradesh', 'pincode': '000001'} # Not passing city here

address1 = Address(**address_dict)

patient_dict = {'name':'Nikhil', 'address': address1} # Not passing age here

patient1 = Patient(**patient_dict)

# Values which were excluded while creating object will be excluded
temp = patient1.model_dump(exclude_unset=True)
print(temp)
print(type(temp))