from typing import List

from app.database import users_db
from app.models.user import User


def list_users() -> List[User]:
    return users_db


def create_user(user: User):
    users_db.append(user)
    return {"message": "User added", "user": user}
