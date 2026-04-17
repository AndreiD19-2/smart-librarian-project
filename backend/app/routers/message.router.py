from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.models import schema as s
from app.services.message_service import MessageService

router = APIRouter(prefix="/messages", tags=["Messages"])

@router.get("/{conversation_id}", response_model=list[s.MessageOut])
def list_messages(conversation_id: str, db: Session = Depends(get_db)):
    return MessageService(db).list_for_conversation(conversation_id)
