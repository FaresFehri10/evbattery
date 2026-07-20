from typing import Annotated
from sqlalchemy import create_engine, select, insert, update, delete, func, and_, or_, not_, desc, asc

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, EmailStr, Field
from sqlmodel import Session
from database import SessionLocal
import bcrypt
from starlette import status

from models import Users
router = APIRouter(
    prefix='/auth',
    tags=['auth']
)

class CreateUserRequest(BaseModel):
    username: str =Field(min_length=6)
    email: EmailStr
    password: str =Field(min_length=8) 
    role: str = Field(min_length=4)
    phone_number: str =Field(pattern=r"^\+?[1-9]\d{7,14}$")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

def hash_password(password: str) -> str:
    hashed = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt(rounds=12)
    )
    return hashed.decode("utf-8")




     


@router.post("/")
async def create_user(db:db_dependency,create_user_request:CreateUserRequest):
        create_user_model = Users(
            email=create_user_request.email,
            role=create_user_request.role,
            hashed_password=hash_password(create_user_request.password),
            is_active=True,
            phone_number=create_user_request.phone_number
        )
        db.add(create_user_model)
        db.commit()


@router.get("/")
async def get_data(db: db_dependency):
    users = db.query(Users).filter().all()
    return users

