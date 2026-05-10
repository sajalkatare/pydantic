from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])] # name should be a string with max length of 50 chars
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120) # age should be greater than 0 and less than 120
    weight: Annotated[float, Field(gt=0, strict=True)] # weight should be greater than 0 and should be a float, not a string
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')] # married should be a boolean value, it can be true, false or null
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)] # allergies should be a list of strings with max length of 5, it can be null as well
    contact_details: Dict[str, str] # contact_details should be a dictionary with string keys and string values, it can contain phone, address, etc.


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'nitish', 'email':'abc@gmail.com', 'linkedin_url':'http://linkedin.com/1322', 'age': '30', 'weight': 75.2,'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)