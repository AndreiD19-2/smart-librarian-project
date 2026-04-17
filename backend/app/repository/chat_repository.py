from sqlalchemy.orm import Session
from app.models import sql_models as m


# === Conversation Management ===
def create_conversation(db: Session, user_id, title: str = None) -> m.Conversation:
    """Creează o nouă conversație."""
    conv = m.Conversation(user_id=user_id, title=title)
    db.add(conv)
    db.flush()
    db.refresh(conv)
    return conv


def get_conversation(db: Session, conv_id):
    """Returnează conversația după ID."""
    return db.query(m.Conversation).filter(m.Conversation.id == conv_id).first()


def list_conversations_for_user(db: Session, user_id):
    """Returnează toate conversațiile unui utilizator."""
    return (
        db.query(m.Conversation)
        .filter(m.Conversation.user_id == user_id)
        .order_by(m.Conversation.created_at.desc())
        .all()
    )


# === Message Management ===
def add_message(db: Session, conversation_id, role: str, content: str) -> m.Message:
    """Adaugă un mesaj nou într-o conversație."""
    msg = m.Message(conversation_id=conversation_id, role=role, content=content)
    db.add(msg)
    db.flush()
    db.refresh(msg)
    return msg


def list_messages_for_conversation(db: Session, conversation_id):
    """Returnează toate mesajele dintr-o conversație."""
    return (
        db.query(m.Message)
        .filter(m.Message.conversation_id == conversation_id)
        .order_by(m.Message.created_at.asc())
        .all()
    )


def delete_conversation(db: Session, conv: m.Conversation):
    """Șterge o conversație și mesajele asociate."""
    db.delete(conv)
    db.flush()


def delete_message(db: Session, msg: m.Message):
    """Șterge un mesaj individual."""
    db.delete(msg)
    db.flush()
