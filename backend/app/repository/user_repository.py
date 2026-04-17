from typing import Iterable, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from app.models import sql_models as m


def list_users(db: Session) -> Iterable[m.User]:
    return db.query(m.User).order_by(m.User.created_at.desc()).all()


def get_by_id(db: Session, user_id: UUID | str) -> Optional[m.User]:
    return db.query(m.User).filter(m.User.id == user_id).first()


def get_by_email(db: Session, email: str) -> Optional[m.User]:
    return db.query(m.User).filter(m.User.email == email).first()


def add(db: Session, user: m.User) -> m.User:
    db.add(user)
    db.flush()
    db.refresh(user)
    return user


def delete(db: Session, user: m.User) -> None:
    db.delete(user)