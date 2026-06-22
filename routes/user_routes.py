from fastapi import APIRouter
from models.user import User

router = APIRouter(tags=["Users"])

users = []

@router.post("/users")
def create_user(user: User):
    users.append(user)
    return {"message": "User Created", "data": user}

@router.get("/users")
def get_users():
    return {"data": users}