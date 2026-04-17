from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import get_current_user
from app.models import schema as s
from app.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=s.ChatResponse)
def chat(request: s.ChatRequest, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    """
    Endpoint principal de chat.
    Primește mesajul utilizatorului, rulează RAG + OpenAI, și returnează răspunsul.
    """
    try:
        return ChatService(db).process_chat(current_user, request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Eroare la procesarea chatului: {e}")
