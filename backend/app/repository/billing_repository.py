from typing import Iterable, Optional

from sqlalchemy.orm import Session

from app.models import sql_models as m


def list_active(db: Session) -> Iterable[m.BillingPlan]:
    return (
        db.query(m.BillingPlan)
        .filter(m.BillingPlan.is_active.is_(True))
        .order_by(m.BillingPlan.price_cents.asc())
        .all()
    )


def get_by_id(db: Session, plan_id: str) -> Optional[m.BillingPlan]:
    return db.query(m.BillingPlan).filter(m.BillingPlan.id == plan_id).first()


def get_by_code(db: Session, code: str) -> Optional[m.BillingPlan]:
    return db.query(m.BillingPlan).filter(m.BillingPlan.code == code).first()


def add(db: Session, plan: m.BillingPlan) -> m.BillingPlan:
    db.add(plan)
    db.flush()
    db.refresh(plan)
    return plan


def update(db: Session, plan: m.BillingPlan, **fields) -> m.BillingPlan:
    for key, value in fields.items():
        if value is not None:
            setattr(plan, key, value)
    db.flush()
    db.refresh(plan)
    return plan