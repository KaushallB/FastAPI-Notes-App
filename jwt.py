from fastapi import FastAPI, HTTPException, Depends, Header
from sqlalchemy.orm import Session
from config.db2 import SessionLocal, engine, Base
from models.users import User
from auth_utils import create_access_token, verify_pw, decode_access_token, hash_pw
from pydantic import BaseModel
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional

Base.metadata.create_all(bind=engine)
app = FastAPI()
security = HTTPBearer()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class CreateUser(BaseModel):
    username: str
    pw: str

@app.post("/signup")
def signup(user: CreateUser, db: Session = Depends(get_db)):
        existing_user = db.query(User).filter(User.username == user.username).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="User already exists")
        hashed_pw = hash_pw(user.pw)
        new_user = User(username=user.username, hashed_pw=hashed_pw)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return  {"username": new_user.username, "id": new_user.id}

@app.post('/login')
def login(user: CreateUser, db: Session = Depends(get_db)):
        db_user = db.query(User).filter(User.username == user.username).first()
        if not db_user or not verify_pw(user.pw, db_user.hashed_pw):
            raise HTTPException(status_code=400, detail="Invalid credentials")
        db_user.hashed_pw = None
        access_token = create_access_token(data={"sub": db_user.username})
        return {"access_token": access_token, "token_type": "bearer", "user": db_user}

@app.get('/protected')
def protected_route(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if not credentials:
            raise HTTPException(status_code=403, detail="Credentials Invalid")
    token = credentials.credentials
    payload = decode_access_token(token)

    if not payload:
            raise HTTPException(status_code=403, detail="Expired or Invalid Token")

    return {"message" : "Route Accessed", "user": payload["sub"]}