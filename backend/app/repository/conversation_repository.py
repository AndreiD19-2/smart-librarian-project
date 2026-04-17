from typing import Iterable, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from app.models import sql_models as m


def add(db: Session, conversation: m.Conversation) -> m.Conversation:
    db.add(conversation)
    db.flush()
    db.refresh(conversation)
    return conversation


def get_by_id(db: Session, conversation_id: UUID | str) -> Optional[m.Conversation]:
    return (
        db.query(m.Conversation)
        .filter(m.Conversation.id == conversation_id)
        .first()
    )


def list_for_user(db: Session, user_id: UUID | str) -> Iterable[m.Conversation]:
    return (
        db.query(m.Conversation)
        .filter(m.Conversation.user_id == user_id)
        .order_by(m.Conversation.created_at.desc())
        .all()
    )