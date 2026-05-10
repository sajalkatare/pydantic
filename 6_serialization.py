from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'gender': 'male', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump()
temp_json = patient1.model_dump()

print(temp)
print(temp_json)
print(type(temp))

# If you want to include only specific fields in the output, you can use the `include` parameter of the `model_dump` method. For example, if you want to include only the `name` and `age` fields in the output, you can do it like this:   

temp2 = patient1.model_dump(include={'name', 'age'})
print(temp2)