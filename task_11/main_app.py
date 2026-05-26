from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel
from itertools import count
from threading import Lock

app = FastAPI()
storage: dict[int, dict] = {}

_id_counter = count(start=1)
_counter_lock = Lock()

def get_next_id() -> int:
    with _counter_lock:
        return next(_id_counter)

class UserCreate(BaseModel):
    name: str
    age: int

class UserResponse(BaseModel):
    user_id: int
    name: str
    age: int

@app.post("/users", response_model=UserResponse, status_code=201)
def add_user(user: UserCreate):
    new_id = get_next_id()
    storage[new_id] = user.model_dump()
    return {"user_id": new_id, **storage[new_id]}

@app.get("/users/{user_id}", response_model=UserResponse)
def fetch_user(user_id: int):
    if user_id not in storage:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id": user_id, **storage[user_id]}

@app.delete("/users/{user_id}", status_code=204)
def remove_user(user_id: int):
    if storage.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)