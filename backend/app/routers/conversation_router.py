from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import get_current_user
from app.models import schema as s
from app.services.conversation_service import ConversationService

router = APIRouter(prefix="/conversations", tags=["Conversations"])

@router.get("/", response_model=list[s.ConversationOut])
def list_conversations(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return ConversationService(db).list_user_conversations(current_user.id)

@router.post("/", response_model=s.ConversationOut)
def create_conversation(data: s.ConversationCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    conv = {"user_id": current_user.id, "title": data.title}
    return ConversationService(db).create_conversation(conv)
