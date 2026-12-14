
from fastapi import FastAPI

app = FastAPI(title="My First Docker FastAPI")

@app.get("/")
def home():
    return {"message": "Hello Ramanji from FastAPI Docker!"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": "John",
        "message": "User fetched successfully"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
