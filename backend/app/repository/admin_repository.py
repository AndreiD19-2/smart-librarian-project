from sqlalchemy.orm import Session
from app.models import sql_models as m


def list_users(db: Session):
    return db.query(m.User).order_by(m.User.created_at.desc()).all()


def get_user(db: Session, user_id: str):
    return db.query(m.User).filter(m.User.id == user_id).first()


def delete_user(db: Session, user: m.User):
    db.delete(user)
    db.flush()


def list_billing_plans(db: Session):
    return db.query(m.BillingPlan).order_by(m.BillingPlan.price_cents.asc()).all()


def get_plan(db: Session, plan_id: str):
    return db.query(m.BillingPlan).filter(m.BillingPlan.id == plan_id).first()


def update_plan(db: Session, plan: m.BillingPlan, **fields):
    for key, value in fields.items():
        if value is not None:
            setattr(plan, key, value)
    db.flush()
    db.refresh(plan)
    return plan
