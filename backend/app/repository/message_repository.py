from typing import Iterable

from sqlalchemy.orm import Session

from app.models import sql_models as m


def add(db: Session, message: m.Message) -> m.Message:
    db.add(message)
    db.flush()
    db.refresh(message)
    return message


def list_for_conversation(db: Session, conversation_id) -> Iterable[m.Message]:
    return (
        db.query(m.Message)
        .filter(m.Message.conversation_id == conversation_id)
        .order_by(m.Message.created_at.asc())
        .all()
    )