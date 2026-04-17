from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from app.core.db import get_db
from app.core.security import get_current_user
from app.services.usage_service import UsageService

router = APIRouter(prefix="/usage", tags=["Usage"])

@router.get("/")
def get_usage(start: date, end: date, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return UsageService(db).get_usage(current_user.id, start, end)
