from fastapi import APIRouter
from models.employee import Employee

router = APIRouter(tags=["Employees"])

employees = []

@router.post("/employees")
def create_employee(employee: Employee):
    employees.append(employee)
    return {"message": "Employee Created", "data": employee}

@router.get("/employees")
def get_employees():
    return {"data": employees}