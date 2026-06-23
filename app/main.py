from fastapi import FastAPI

from app.database.database import engine
from app.models.user import User

User.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}