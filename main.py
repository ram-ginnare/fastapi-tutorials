from fastapi import FastAPI, Path,HTTPException, Query
import json
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Patient Management System API"}

@app.get("/about") 
def read_about():
    return {"message": "A fully functional Patient Management System API built with FastAPI."}

@app.get("/view")
def view():
    data = load_patient_data()
    return data

def load_patient_data():
    with open("patients.json", "r") as file:
        data = json.load(file)  
    return data

@app.get("/patient/{patient_id}")
def get_patient(patient_id: str = Path(..., description="The ID of the patient to retrieve", example="P007")):
    # Load patient data from the JSON file
    data = load_patient_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found.")

@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="The field to sort patients by (e.g., 'name', 'age')", example="name"),
                  order: str = Query("asc", description="The order to sort patients by (e.g., 'asc', 'desc')", example="asc")):
    
    valid_sort_fields = ["name", "age", "gender"]
    if sort_by not in valid_sort_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Valid options are: {', '.join(valid_sort_fields)}")   
    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order. Valid options are: 'asc', 'desc'")
    
    data = load_patient_data()
    sorted_data = sorted(data.values(), key=lambda x: x[sort_by], reverse=(order == "desc"))
    return sorted_data