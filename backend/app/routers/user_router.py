from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import get_current_user, require_admin
from app.models import schema as s
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[s.UserOut])
def list_users(
    db: Session = Depends(get_db),
    _: s.UserOut = Depends(require_admin),  # doar adminul poate lista
):
    service = UserService(db)
    return service.list_users()


@router.get("/me", response_model=s.UserOut)
def get_current_user_info(current_user = Depends(get_current_user)):
    return current_user


@router.post("/", response_model=s.UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user_data: s.UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    try:
        return service.create_user(user_data.dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
