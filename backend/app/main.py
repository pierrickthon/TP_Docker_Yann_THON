from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from datetime import datetime, timedelta

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

SECRET_KEY = "change_me"
ALGORITHM = "HS256"

fake_user = {
    "username": "admin",
    "password": "admin"
}

tasks = []

def create_token(username: str):
    payload = {
        "sub": username,
        "exp": datetime.utcnow() + timedelta(hours=1)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["sub"]
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.post("/login")
def login(username: str, password: str):
    if username == fake_user["username"] and password == fake_user["password"]:
        return {"access_token": create_token(username), "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Bad credentials")

@app.get("/tasks")
def get_tasks(user: str = Depends(get_current_user)):
    return tasks

@app.post("/tasks")
def add_task(task: dict, user: str = Depends(get_current_user)):
    tasks.append(task)
    return {"message": "Task added"}

@app.delete("/tasks/{index}")
def delete_task(index: int, user: str = Depends(get_current_user)):
    try:
        tasks.pop(index)
        return {"message": "Task deleted"}
    except:
        raise HTTPException(status_code=404, detail="Task not found")
