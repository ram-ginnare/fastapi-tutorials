from pydantic import BaseModel
from typing import List, Dict

class Patient(BaseModel):
    name: str
    age: int
    diagnosis: str
    medical_history: List[str]
    contacts: Dict[str, str]

# without pydantic, we can define a simple function to insert data and print it out. Here's an example:
def insert_data(name: str, age: int):

    if type(name) == str and type(age) == int:
        print(f"Name: {name}, Age: {age}")
    else:
        raise TypeError("Invalid data types. Name must be a string and age must be an integer.")

insert_data(name="John Doe", age=30)

# defining a function to insert data using pydantic for validation
def insert_data_with_pydantic(patient: Patient):
    print(f"Patient info ready for insertion: Name: {patient.name}, Age: {patient.age}, Diagnosis: {patient.diagnosis}, Medical History: {patient.medical_history}, Contacts: {patient.contacts}")

# defining a function to update patient data using pydantic for validation
def update_patient_data(patient: Patient):
    # Here you can implement the logic to update the patient data in your database or data structure
    print(f"Updating patient info: Name: {patient.name}, Age: {patient.age}, Diagnosis: {patient.diagnosis}, Medical History: {patient.medical_history}, Contacts: {patient.contacts}")

patient_data = Patient(name="Jane Smith", 
                       age=25, diagnosis="Flu", 
                       medical_history=["Allergy to penicillin"], 
                       contacts={"Primary Care Physician": "Dr. Johnson"})
insert_data_with_pydantic(patient_data)
# update_patient_data(patient_data)
