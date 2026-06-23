from fastapi import APIRouter

from app.models.user import User
from app.services.user_service import create_user, list_users

router = APIRouter()

@router.get("/users")
def read_users():
    return list_users()

@router.post("/users")
def add_user(user: User):
    return create_user(user)
