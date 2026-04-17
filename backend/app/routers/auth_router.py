# app/routers/auth_router.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.services.auth_service import AuthService
from app.models import schema as s
from app.core.security import get_current_user

router = APIRouter(prefix="/auth", tags=["Auth"])
from pydantic import BaseModel

class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/register", response_model=s.UserOut)
def register(user_data: s.UserCreate, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.register(
        email=user_data.email,
        name=user_data.name,
        password=user_data.password,
        role=user_data.role,
    )

@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.login_user(email=data.email, password=data.password)



@router.get("/me", response_model=s.UserOut)
def get_me(current_user=Depends(get_current_user)):
    return current_user


@router.post("/forgot-password")
def forgot_password(email: str, db: Session = Depends(get_db)):
    """
    Creează un token temporar pentru resetarea parolei.
    În producție, acesta ar fi trimis prin email.
    """
    service = AuthService(db)
    return service.start_password_reset(email)


@router.post("/reset-password")
def reset_password(token: str, new_password: str, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.reset_password(token, new_password)
