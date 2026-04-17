from typing import Iterable, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from app.models import sql_models as m


def get_by_id(db: Session, sub_id: int | str) -> Optional[m.Subscription]:
    return db.query(m.Subscription).filter(m.Subscription.id == sub_id).first()


def get_active_for_user(db: Session, user_id: UUID | str) -> Optional[m.Subscription]:
    return (
        db.query(m.Subscription)
        .filter(
            m.Subscription.user_id == user_id,
            m.Subscription.status.in_(("trialing", "active")),
        )
        .order_by(m.Subscription.created_at.desc())
        .first()
    )


def list_for_user(db: Session, user_id: UUID | str) -> Iterable[m.Subscription]:
    return (
        db.query(m.Subscription)
        .filter(m.Subscription.user_id == user_id)
        .order_by(m.Subscription.created_at.desc())
        .all()
    )


def add(db: Session, sub: m.Subscription) -> m.Subscription:
    db.add(sub)
    db.flush()
    db.refresh(sub)
    return sub