from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# THIS IS IMPORTANT — allows HTML page to talk to your API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

users_db = [
    {"id": 1, "name": "Alice", "age": 30, "city": "Delhi"},
    {"id": 2, "name": "Bob", "age": 25, "city": "Mumbai"},
]

class User(BaseModel):
    name: str
    age: int
    city: str

@app.get("/users")
def get_users():
    return users_db

@app.post("/users")
def create_user(user: User):
    new_user = {
        "id": len(users_db) + 1,
        "name": user.name,
        "age": user.age,
        "city": user.city
    }
    users_db.append(new_user)
    return new_user