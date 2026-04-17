from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import get_current_user
from app.services.account_service import AccountService

router = APIRouter(prefix="/account", tags=["Account"])


class ProfileOut(BaseModel):
    id: str
    email: EmailStr
    name: str | None
    role: str
    created_at: str


class PasswordChangeIn(BaseModel):
    old_password: str = Field(min_length=6)
    new_password: str = Field(min_length=8, max_length=72)


@router.get("/me", response_model=ProfileOut)
def my_profile(db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Returnează profilul utilizatorului curent."""
    return AccountService(db).get_profile(user)


@router.post("/password")
def change_password(data: PasswordChangeIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Schimbă parola utilizatorului curent."""
    try:
        return AccountService(db).change_password(user, data.old_password, data.new_password)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/overview")
def overview(db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Returnează datele despre abonament și consum."""
    return AccountService(db).get_overview(user)
