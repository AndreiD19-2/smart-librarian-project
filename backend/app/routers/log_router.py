from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.services.log_service import LogService

router = APIRouter(prefix="/logs", tags=["Logs"])

@router.post("/")
def add_log(data: dict, db: Session = Depends(get_db)):
    return LogService(db).log_event(
        level=data.get("level", "INFO"),
        message=data.get("message", ""),
        user_id=data.get("user_id"),
        context=data.get("context"),
    )
