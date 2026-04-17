# app/repository/auth_repository.py
from sqlalchemy.orm import Session
from typing import Optional
from app.models import sql_models as m


def get_by_email(db: Session, email: str) -> Optional[m.User]:
    """Returnează un utilizator după email."""
    return db.query(m.User).filter(m.User.email == email).first()


def get_by_id(db: Session, user_id: str) -> Optional[m.User]:
    """Returnează un utilizator după ID."""
    return db.query(m.User).filter(m.User.id == user_id).first()


def add(db: Session, user: m.User) -> m.User:
    """Adaugă un utilizator nou în baza de date."""
    db.add(user)
    db.flush()
    db.refresh(user)
    return user
