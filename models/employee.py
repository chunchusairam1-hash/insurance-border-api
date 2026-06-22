from pydantic import BaseModel

class Employee(BaseModel):
    employee_id: int
    employee_name: str
    department: str