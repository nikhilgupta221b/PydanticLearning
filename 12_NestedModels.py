from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pincode: str

class Patient(BaseModel):
    name: str
    age: int
    address: Address # Nesting the Pydantic Model

address_dict = {'city': 'Noida', 'state':'Uttar Pradesh', 'pincode': '000001'}

# Create an Address object
address1 = Address(**address_dict)

# Pass that object to Address object creation
patient_dict = {'name':'Nikhil', 'age': 22, 'address': address1}

patient1 = Patient(**patient_dict)

print(patient1.name)
print(patient1.address.city)
print(patient1.address.pincode)