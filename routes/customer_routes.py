from fastapi import APIRouter
from models.customer import Customer

router = APIRouter(tags=["Customers"])

customers = []

@router.post("/customers")
def create_customer(customer: Customer):
    customers.append(customer)
    return {"message": "Customer Created", "data": customer}

@router.get("/customers")
def get_customers():
    return {"data": customers}